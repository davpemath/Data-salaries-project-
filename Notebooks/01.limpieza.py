# =========================
# 1. LIBRERÍAS
# =========================
import os
import pandas as pd

os.makedirs("data/raw", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)
os.makedirs("outputs/figures", exist_ok=True)
# =========================
# 2. CARGA DE DATOS
# =========================
df = pd.read_csv("data/ds_salaries.csv")

# Vista inicial
df.head()
# =========================
# 3. EXPLORACIÓN BÁSICA
# =========================

print("Shape:", df.shape)
print("\nInfo:")
print(df.info())

print("\nValores nulos:")
print(df.isnull().sum())

print("\nDuplicados:", df.duplicated().sum())
# =========================
# 4. LIMPIEZA
# =========================

# 4.1 Eliminar duplicados
df = df.drop_duplicates()
# 4.2 Revisar columnas
df.columns
# 4.3 (Opcional) eliminar columnas innecesarias
# En este dataset normalmente existe una columna index tipo "Unnamed: 0"
if "Unnamed: 0" in df.columns:
    df = df.drop(columns=["Unnamed: 0"])
    # =========================
# 5. VALIDACIÓN DE TIPOS DE DATOS
# =========================
df.dtypes
# =========================
# 6. ESTANDARIZACIÓN (BUENA PRÁCTICA)
# =========================

# Pasar todo a minúsculas en columnas tipo texto
cols_texto = df.select_dtypes(include="object").columns

for col in cols_texto:
    df[col] = df[col].str.lower().str.strip()   
    # =========================
# 7. ANÁLISIS RÁPIDO DESPUÉS DE LIMPIEZA
# =========================

print("Shape final:", df.shape)
print("\nNulos finales:")
print(df.isnull().sum())

df.head()   
# =========================
# 8. EXPORTAR DATOS LIMPIOS
# =========================
# Crear carpeta si no existe
os.makedirs("data/processed", exist_ok=True)

# Guardar archivo limpio
df.to_csv("data/processed/ds_salaries_clean.csv", index=False)

print("Archivo guardado correctamente en data/processed/")
