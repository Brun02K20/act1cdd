import yaml
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 1. Leer el archivo YAML
with open("datos.yaml", "r", encoding="utf-8") as f:
    data = yaml.safe_load(f)

# 2. Extraer la lista de años
datos_por_año = data['indicadores_economicos_argentina']['datos_por_año']

# 3. Normalizar columnas
# Definimos todas las columnas que queremos
columnas = [
    'año',
    'pib_ppp_mill_usd',
    'pib_per_capita_ppp_usd',
    'pib_nominal_mill_usd',
    'pib_per_capita_nominal_usd',
    'pib_crecimiento_real_pct',
    'inflacion_pct',
    'desempleo_pct',
    'deuda_publica_pct_gdp'
]

# Crear DataFrame asegurando que todas las columnas existan
df = pd.DataFrame([{col: año.get(col, np.nan) for col in columnas} for año in datos_por_año])

# 4. Configurar el gráfico con ejes múltiples
fig, ax1 = plt.subplots(figsize=(14, 7))

# Eje izquierdo: PIB y PIB per cápita
ax1.plot(df['año'], df['pib_ppp_mill_usd'], label='PIB PPP (mill USD)', color='blue', linewidth=2)
ax1.plot(df['año'], df['pib_nominal_mill_usd'], label='PIB Nominal (mill USD)', color='green', linewidth=2)
ax1.plot(df['año'], df['pib_per_capita_ppp_usd'], label='PIB per cápita PPP (USD)', color='orange', linestyle='--')
ax1.plot(df['año'], df['pib_per_capita_nominal_usd'], label='PIB per cápita Nominal (USD)', color='red', linestyle='--')
ax1.set_xlabel("Año")
ax1.set_ylabel("Millones de USD / USD per cápita")
ax1.tick_params(axis='y')
ax1.grid(True)

# Eje derecho: indicadores porcentuales
ax2 = ax1.twinx()

# Solo graficamos columnas que existan
for col, label, color, style in [
    ('inflacion_pct', 'Inflación (%)', 'purple', ':'),
    ('desempleo_pct', 'Desempleo (%)', 'brown', '-.'),
    ('deuda_publica_pct_gdp', 'Deuda Pública (% PIB)', 'black', '-')
]:
    if col in df.columns:
        ax2.plot(df['año'], df[col], label=label, color=color, linestyle=style)

ax2.set_ylabel("Porcentaje")
ax2.tick_params(axis='y')

# Combinar leyendas de ambos ejes
lines_1, labels_1 = ax1.get_legend_handles_labels()
lines_2, labels_2 = ax2.get_legend_handles_labels()
ax1.legend(lines_1 + lines_2, labels_1 + labels_2, loc='upper left')

plt.title("Indicadores Económicos de Argentina (1980-2023)")
plt.show()
