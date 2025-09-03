import os
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler
from sklearn.impute import SimpleImputer
from sklearn.compose import TransformedTargetRegressor
import xgboost as xgb

class XGBRegressor:
    def predict(self, file, fileFormat, mode, user_id, k=5):
        print("XGBRegressor")
        # --- 1) Cargar TRAIN según 'mode' ---
        base_path = os.path.dirname(os.path.abspath(__file__))
        if mode and user_id == 2:
            csv_path = os.path.join(base_path, "..", "resources", "Danii_Desglose15_Unido45_plataforma.csv")
        elif mode and user_id == 3:
            csv_path = os.path.join(base_path, "..", "resources", "Aleex_Desglose15_Unido45_plataforma.csv")
        else:
            csv_path = os.path.join(base_path, "..", "resources", "DaniiAleex_Desglose15_Unido45_plataforma.csv")
        
        df_train = pd.read_csv(csv_path)

        # --- 2) Cargar PRED según 'fileFormat' ---
        if fileFormat == ".csv":
            df_pred = pd.read_csv(file)
        elif fileFormat == ".xlsx":
            df_pred = pd.read_excel(file)
        else:
            raise ValueError("fileFormat must be '.csv' or '.xlsx'")

        # Limpieza nombres (evita espacios raros)
        #df_train.columns = df_train.columns.str.strip()
        #df_pred.columns  = df_pred.columns.str.strip()

        # --- 3) Preparar X/y y excluir columnas no predictoras ---
        excluded_columns = {
            'ID','Segmento1','Segmento2','Segmento3','SubSegmento',
            'TiempoRestante','HSR por minuto','DSL'
        }

        """
        X_train = df_train.drop(columns=[c for c in df_train.columns if c in excluded_columns], errors='ignore')
        y_train = df_train['DSL']

        X_pred = df_pred.drop(columns=[c for c in df_pred.columns if c in excluded_columns], errors='ignore')
        """

        X_train = df_train.drop(columns=excluded_columns, errors='ignore')
        y_train = df_train['DSL']

        X_pred = df_pred.drop(columns=excluded_columns, errors='ignore')

        # Numérico + alinear columnas
        #X_train = X_train.apply(pd.to_numeric, errors='coerce')
        #X_pred  = X_pred.apply(pd.to_numeric, errors='coerce')
        #X_pred  = X_pred.reindex(columns=X_train.columns)

        # --- 4) Modelo: Imputer + MinMax en X + XGB, y MinMax en y con TTR ---
        reg_x = Pipeline(steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler_x", MinMaxScaler()),
            ("xgb", xgb.XGBRegressor(
                objective="reg:squarederror",
                n_estimators=400,
                learning_rate=0.05,
                max_depth=5,
                subsample=0.9,
                colsample_bytree=0.9,
                reg_lambda=1.0,
                random_state=42,
                n_jobs=1  # evita multiprocessing dentro del servidor
            ))
        ])
        model = TransformedTargetRegressor(
            regressor=reg_x,
            transformer=MinMaxScaler()  # normaliza y y desnormaliza al predecir
        )

        # --- 5) Fiabilidad global con K-Fold (MAE/R2 media ± std) ---
        cv_metrics = None
        n_samples = len(y_train)
        effective_k = min(max(2, k), n_samples)
        if effective_k >= 2:
            cv = KFold(n_splits=effective_k, shuffle=True, random_state=42)
            scores = cross_validate(
                model, X_train, y_train,
                scoring={'mae': 'neg_mean_absolute_error', 'r2': 'r2'},
                cv=cv, n_jobs=1, return_train_score=False
            )
            mae_vals = -scores['test_mae']
            r2_vals  = scores['test_r2']
            cv_metrics = {
                "mae_mean": float(mae_vals.mean()),
                "mae_std":  float(mae_vals.std(ddof=1)),
                "r2_mean":  float(r2_vals.mean()),
                "r2_std":   float(r2_vals.std(ddof=1)),
                "k":        int(effective_k)
            }

        # --- 6) Entrenar en TODO el train y predecir ---
        model.fit(X_train, y_train)
        y_pred_original = model.predict(X_pred)  # escala original (desnormalizado)

        # También devolver versión 0–1 con el MISMO scaler de y del TTR
        y_scaler = model.transformer_
        y_pred_norm = y_scaler.transform(y_pred_original.reshape(-1, 1)).ravel()

        # (Opcional) Importancias de características de XGB
        """
        xgb_inner = model.regressor_.named_steps["xgb"]
        feature_importances = xgb_inner.feature_importances_.tolist()
        feature_names = X_train.columns.tolist()
            "feature_importance": {
                "features": feature_names,
                "importances": feature_importances
            }
        """

        # --- 7) Resultado listo para JSON ---
        result = {
            "cv_reliability": cv_metrics,               # MAE/R2 media±std
            "dsl_pred": y_pred_original.tolist(),       # escala original
            "dsl_pred_norm_0_1": y_pred_norm.tolist(),  # normalizado 0–1
        }
        #print(result)
        return result