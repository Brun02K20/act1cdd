
# Proyecto de Visualización de Indicadores Económicos de Argentina 

Este proyecto permite leer y graficar indicadores económicos de Argentina desde un archivo YAML que contiene datos históricos desde 1980 hasta 2023. Las métricas incluyen PIB (PPP y nominal), PIB per cápita, crecimiento real del PIB, inflación, desempleo y deuda pública. 

## Instalación 
### 1. Clonar el repositorio: 
```bash
  git clone https://github.com/Brun02K20/act1cdd.git
``` 

### 2. Instalar las dependencias:
```bash
  pip install pyyaml pandas numpy matplotlib
```  

Nota: se recomienda usar un entorno virtual (venv) para no afectar otras instalaciones de Python. 

### 3. Ejecutar el script principal desde la terminal: 
```bash
  python main.py 
```  


Esto generará un gráfico con los indicadores económicos, mostrando los valores de PIB y PIB per cápita en el eje izquierdo, y los indicadores porcentuales (inflación, desempleo y deuda pública) en el eje derecho. 

## Estructura del proyecto 
```bash
  act1/
├── main.py         # Script principal que carga los datos y genera el gráfico
└── datos.yaml      # Archivo con los indicadores económicos de Argentina en formato YAML
```  
