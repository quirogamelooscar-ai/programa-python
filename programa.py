# ----------------------
# PASO 1: Definir datos
# ----------------------

# Matriz del menú: [Nombre, Categoría, Precio base]
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Ensalada César", "Ensaladas", 12000],
    ["Pasta Carbonara", "Platos principales", 25000],
    ["Jugo de frutas", "Bebidas", 5000],
    ["Pizza mediana", "Comida rápida", 32000],
    ["Sopa de verduras", "Sopas", 9500]
]

# Parámetros de la promoción
categoria_objetivo = "Comida rápida"
umbral_precio = 15000
descuento = 0.15  # 15%

# ----------------------
# PASO 2: Función para calcular precio final
# ----------------------

def calcular_precio_final(precio_base, categoria):
    """Calcula el precio final aplicando descuento si corresponde"""
    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_descuento = precio_base * (1 - descuento)
        return round(precio_descuento, 2), True  # True = se aplicó descuento
    else:
        return round(precio_base, 2), False       # False = sin descuento

# ----------------------
# PASO 3: Procesar y mostrar resultados
# ----------------------

print("=" * 65)
print(f"{'PRODUCTO':<20} | {'PRECIO BASE':>12} | {'PRECIO FINAL':>14} | {'DESCUENTO':>10}")
print("-" * 65)

for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final, aplico_descuento = calcular_precio_final(precio_base, categoria)
    estado = "✅ 15%" if aplico_descuento else "❌ No"
    print(f"{nombre:<20} | ${precio_base:>11,.2f} | ${precio_final:>13,.2f} | {estado:>10}")

print("=" * 65)
print(f"\n📌 Promoción: 15% de descuento en '{categoria_objetivo}' con precio > ${umbral_precio:,}")
