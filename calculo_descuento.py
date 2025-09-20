# CalculoDescuentoPython.py

def calcular_descuento(monto_total: float, porcentaje_descuento: float = 10.0) -> float:
    """
    Calcula el monto del descuento.
    Parámetros:
      monto_total: monto total de la compra (>= 0)
      porcentaje_descuento: porcentaje a aplicar (por ejemplo 10.0 para 10%)
    Retorna:
      monto_del_descuento (float)
    """
    if monto_total < 0:
        raise ValueError("monto_total debe ser >= 0")
    if porcentaje_descuento < 0:
        raise ValueError("porcentaje_descuento debe ser >= 0")
    descuento = monto_total * (porcentaje_descuento / 100.0)
    return descuento


if __name__ == "__main__":
    # Llamada 1: usando porcentaje por defecto (10%)
    monto1 = 150.0
    descuento1 = calcular_descuento(monto1)  # usa 10% por defecto
    monto_final1 = monto1 - descuento1
    print(f"Monto: ${monto1:.2f} | Descuento: ${descuento1:.2f} | A pagar: ${monto_final1:.2f}")

    # Llamada 2: especificando porcentaje (ej. 15%)
    monto2 = 200.0
    porcentaje2 = 15.0
    descuento2 = calcular_descuento(monto2, porcentaje2)
    monto_final2 = monto2 - descuento2
    print(f"Monto: ${monto2:.2f} | Descuento ({porcentaje2:.0f}%): ${descuento2:.2f} | A pagar: ${monto_final2:.2f}")
