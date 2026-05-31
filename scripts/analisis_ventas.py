import pandas as pd
import matplotlib.pyplot as plt

# --- CARGA DE DATOS ---
# Leemos el dataset desde la carpeta /datos usando ruta relativa
df = pd.read_csv("../datos/ventas.csv")

# Convertimos la fecha a tipo datetime para poder agrupar por mes
df["sales_date"] = pd.to_datetime(df["sales_date"])

# --- INDICADORES BÁSICOS ---
# Calculamos métricas generales del negocio
ventas_totales = df["sales_amount"].sum()
venta_promedio = df["sales_amount"].mean()
venta_maxima = df["sales_amount"].max()
venta_minima = df["sales_amount"].min()

print("=== INDICADORES DE VENTAS 2024 ===")
print(f"Ventas totales:        ${ventas_totales:,.2f}")
print(f"Venta promedio diaria: ${venta_promedio:,.2f}")
print(f"Venta máxima:          ${venta_maxima:,.2f}")
print(f"Venta mínima:          ${venta_minima:,.2f}")

# --- VENTAS POR MES ---
# Agrupamos por mes para analizar la evolución temporal
df["mes"] = df["sales_date"].dt.to_period("M")
ventas_por_mes = df.groupby("mes")["sales_amount"].sum()

print("\n=== VENTAS POR MES ===")
print(ventas_por_mes)

# Identificamos el mes con mayor y menor venta
mes_mayor = ventas_por_mes.idxmax()
mes_menor = ventas_por_mes.idxmin()
print(f"\nMes con mayor venta: {mes_mayor} (${ventas_por_mes[mes_mayor]:,.2f})")
print(f"Mes con menor venta: {mes_menor} (${ventas_por_mes[mes_menor]:,.2f})")

# --- GRÁFICO ---
# Visualizamos la evolución mensual de ventas
fig, ax = plt.subplots(figsize=(12, 5))
ventas_por_mes.plot(kind="bar", ax=ax, color="steelblue", edgecolor="white")
ax.set_title("Evolución de Ventas Mensuales - 2024", fontsize=14, fontweight="bold")
ax.set_xlabel("Mes", fontsize=11)
ax.set_ylabel("Monto Total ($)", fontsize=11)
ax.tick_params(axis="x", rotation=45)
plt.tight_layout()

# Guardamos el gráfico en /resultados
plt.savefig("../resultados/grafico_ventas.png", dpi=150)
print("\n✅ Gráfico guardado en /resultados/grafico_ventas.png")
