# ============================================================
# PROBLEMA DE LA SUBSECUENCIA COMÚN MÁS LARGA (LCS)
# ------------------------------------------------------------
# Autor: Tu Nombre
#
# Descripción:
# Este programa resuelve el problema clásico de
# Programación Dinámica llamado:
#
# Longest Common Subsequence (LCS)
#
# Objetivo:
# Encontrar la subsecuencia más larga común entre
# dos cadenas de texto.
#
# Importante:
# - Debe mantener el orden
# - No necesita estar consecutiva
#
# Aplicación real:
# Comparación de ADN en biotecnología,
# análisis de texto, control de versiones,
# correctores automáticos y sistemas de búsqueda.
#
# Compatible con:
# Python 3 / Visual Studio / VS Code
# ============================================================


def lcs(texto1, texto2):
    """
    Función principal que calcula la longitud
    de la subsecuencia común más larga.

    Parámetros:
    texto1 -> primera cadena
    texto2 -> segunda cadena

    Retorna:
    longitud de la LCS
    """

    # --------------------------------------------------------
    # Obtener longitudes de ambas cadenas
    # --------------------------------------------------------
    n = len(texto1)
    m = len(texto2)

    # --------------------------------------------------------
    # Crear matriz DP
    #
    # dp[i][j] representa:
    # la longitud de la LCS entre los primeros
    # i caracteres de texto1 y
    # j caracteres de texto2
    #
    # Tamaño:
    # (n+1) x (m+1)
    #
    # Inicializada en 0
    # --------------------------------------------------------
    dp = []

    for i in range(n + 1):
        fila = []

        for j in range(m + 1):
            fila.append(0)

        dp.append(fila)

    # --------------------------------------------------------
    # Llenado de la tabla DP
    # --------------------------------------------------------
    for i in range(1, n + 1):
        for j in range(1, m + 1):

            # --------------------------------------------
            # Si los caracteres coinciden
            # sumamos 1 al valor diagonal anterior
            # --------------------------------------------
            if texto1[i - 1] == texto2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1

            # --------------------------------------------
            # Si no coinciden
            # tomamos el máximo entre:
            # izquierda o arriba
            # --------------------------------------------
            else:
                dp[i][j] = max(
                    dp[i - 1][j],
                    dp[i][j - 1]
                )

    # --------------------------------------------------------
    # Resultado final:
    # esquina inferior derecha
    # --------------------------------------------------------
    return dp[n][m]


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================

# Primera cadena de texto
texto1 = "ABCBDAB"

# Segunda cadena de texto
texto2 = "BDCAB"

# Llamar función principal
resultado = lcs(texto1, texto2)

# Mostrar resultado final
print("====================================")
print("SUBSECUENCIA COMÚN MÁS LARGA (LCS)")
print("====================================")
print("Texto 1:", texto1)
print("Texto 2:", texto2)
print("Longitud de la LCS:", resultado)
print("====================================")