import os
import numpy as np
import pandas as pd
from sklearn.model_selection import KFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import MinMaxScaler
from sklearn.neural_network import MLPRegressor
from sklearn.compose import TransformedTargetRegressor

class Perceptron:
    def predict(self, file, fileFormat, mode, user_id, k = 5):
        print("Perceptron")
        # 1) Cargar TRAIN según 'mode'
        base_path = os.path.dirname(os.path.abspath(__file__))  # Carpeta donde está este script
        if mode and user_id == 2:
            csv_path = os.path.join(base_path, "..", "resources", "Danii_Desglose15_Unido45_plataforma.csv")
        elif mode and user_id == 3:
            csv_path = os.path.join(base_path, "..", "resources", "Aleex_Desglose15_Unido45_plataforma.csv")
        else:
            csv_path = os.path.join(base_path, "..", "resources", "DaniiAleex_Desglose15_Unido45_plataforma.csv")
        
        df_train = pd.read_csv(csv_path)

        # 2) Cargar PRED según 'fileFormat'
        if fileFormat == ".csv":
            df_pred = pd.read_csv(file)
        elif fileFormat == ".xlsx":
            df_pred = pd.read_excel(file)
        else:
            raise ValueError("fileFormat must be '.csv' or '.xlsx'")
        
        # Limpieza de nombres de columnas (por si hay espacios/variantes)
        #df_train.columns = df_train.columns.str.strip()
        #df_pred.columns  = df_pred.columns.str.strip()

        # 3) Definir columnas excluidas
        excluded_columns = {
            'ID', 'Segmento1', 'Segmento2', 'Segmento3', 'SubSegmento',
            'TiempoRestante', 'HSR por minuto', 'DSL'
        }

        # 4) Preparar X/y (train) y X (pred)
        X_train = df_train.drop(columns=excluded_columns, errors='ignore')
        y_train = df_train['DSL']

        X_pred = df_pred.drop(columns=excluded_columns, errors='ignore')

        # Asegurar tipo numérico (convierte no numéricas a NaN)
        #X_train = X_train.apply(pd.to_numeric, errors='coerce')
        #X_pred  = X_pred.apply(pd.to_numeric, errors='coerce')

        
        # Alinear columnas de pred a las de train
        #X_pred = X_pred.reindex(columns=X_train.columns)

        # --- 4) Modelo: MinMax en X + MLP, y MinMax en y con TTR ---
        reg_x = Pipeline(steps=[
            ("scaler_x", MinMaxScaler()),
            ("mlp", MLPRegressor(hidden_layer_sizes=(64, 32),
                                 max_iter=1000, random_state=42))
        ])
        # Transforma y con MinMax y destransforma al predecir
        model = TransformedTargetRegressor(regressor=reg_x,
                                           transformer=MinMaxScaler())

        # --- 5) Fiabilidad global con K-Fold (MAE/R2 media ± std) ---
        cv_metrics = None
        n_samples = len(y_train)
        effective_k = min(max(2, k), n_samples)  # k en [2, n]
        if effective_k >= 2:
            cv = KFold(n_splits=effective_k, shuffle=True, random_state=42)
            scores = cross_validate(
                model, X_train, y_train,
                scoring={'mae': 'neg_mean_absolute_error', 'r2': 'r2'},
                cv=cv, n_jobs=1, return_train_score=False
            )
            mae_vals = -scores['test_mae']  # convertir a positivo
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
        y_pred_original = model.predict(X_pred)  # ya en escala original (desnormalizado)

        # Obtener también el valor normalizado 0–1 con el MISMO scaler de y
        # (ajustado en el fit anterior por TTR)
        y_scaler = model.transformer_          # MinMaxScaler ajustado con y_train
        y_pred_norm = y_scaler.transform(y_pred_original.reshape(-1, 1)).ravel()

        # --- 7) Devolver resultados ---
        result = {
            "cv_reliability": cv_metrics,          # media±std MAE/R2 (global)
            "dsl_pred": y_pred_original.tolist(),  # escala original
            "dsl_pred_norm_0_1": y_pred_norm.tolist()  # normalizado 0–1 respecto a histórico
        }
        #print(result)
        return result

        
        """
        # 5) Entrenar MLP
        mlp = MLPRegressor(hidden_layer_sizes=(64, 32), max_iter=1000, random_state=42)
        mlp.fit(X_train, y_train)

        # 6) Predecir DSL
        y_pred = mlp.predict(X_pred)
        
        return y_pred.tolist()
        """
