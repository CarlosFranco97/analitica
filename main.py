#Traer un registro de N ventas para analizar con pandas
#Primeros pasos con pandas

from data.listasSimuladas import generar_ventas
from notebook.graficarBarras import generarBarra;
from notebook.generarReportes import crearTabla;
import pandas as pd

datos_simulados=generar_ventas(1000)

#Organizando la fuente de datos con pandas
tablaOrdenada=pd.DataFrame(datos_simulados)

#1. Obtener la informacion general de la fuente de datos
#print(tablaOrdenada.info())

#2. Obtener la informacion estadistica basica (descriptiva) de la fuente de datos
#print(tablaOrdenada.describe())

#3. Obtener la informacion de los primeros N registros de la fuente de datos
#print(tablaOrdenada.head(20))

#4. Obtener la informacion de los ultimos N registros de la fuente de datos
#print(tablaOrdenada.tail(20))

#5. Acceder a una columna (Seleccionar) en especifico
#print(tablaOrdenada["vendedor"])

#6. TAREA como hago para acceder a varias columnas al mismo tiempo

#7. PUEDO APLICAR AGRUPACIONES (AGRUPAR DATOS NUMERICOS Y STRING)
#print(tablaOrdenada.groupby("producto")["total"].sum())
#print(tablaOrdenada.groupby("vendedor")["total"].sum())
#print(tablaOrdenada.groupby("fecha")["total"].sum().head(31))


##################################################################################
#TRANSFORMANDO DATOS CON PANDAS 
#APLICANDO FILTROS O DATA QUERIES

#PROFE
#Yo puedo obtener de los datos las ventas realizadas en enero de 2025?
queryUno=tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31' ")
crearTabla(queryUno, "reportes/reporte_ventas_enero_2025.html", "Reporte de ventas Enero 2025", 200);
#Yo como adminsitrador del PV puedo ver la cantidad mayor o iguales 3?
queryDos=tablaOrdenada.query("cantidad >= 3")
#Yo como administrador del PV puedo ver cuales fueron las ventas del producto JEAN AJUSTADO
queryTres=tablaOrdenada.query("producto == 'Jean ajustado' ")
#Yo puedo puedo obtener las ventas de tallas M O L
tallasFiltradas=['M','L']
queryCuatro=tablaOrdenada.query("talla.isin(@tallasFiltradas)")
crearTabla(queryCuatro, "reportes/reporte_ventas_tallas_M_L.html", "Reporte de ventas tallas M y L", 200);
#Yo como lider de bodega puedo acceder a los productos cuyo preciounitario  entre los 150k y 300k
queryCinco=tablaOrdenada.query("precioUnitario >=150000 and precioUnitario<= 300000")
crearTabla(queryCinco, "reportes/reporte_ventas_precioUnitario_150k_300k.html", "Reporte de ventas precio unitario entre 150k y 300k", 200);
#Yo puedo ver las ventas que hizo Juan Jose Gallego
querySeis=tablaOrdenada.query("vendedor == 'Juan Jose Gallego' ")
#Yo puedo obtener las ventas de los fines de semana
#Cree una columna con el numero del dia de la semana Lunes=0, Domingo=6
tablaOrdenada["fecha"]=pd.to_datetime(tablaOrdenada["fecha"])
tablaOrdenada["dia_semana"]=tablaOrdenada["fecha"].dt.day_of_week
queriSiete=tablaOrdenada.query("dia_semana == 5 and dia_semana == 6")
#Yo puedo ver ventas cuyo total sea mayor a 1Millon
queryOcho=tablaOrdenada.query("total > 1000000 ")
#Yo quiero ver todas las ventas de todos los prductos excluyendo las faldas
queryNueve=tablaOrdenada.query("producto!='Falda'")
#yo puedo ver las ventas entre dos fechas especificas
queryDiez=tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31' ")
#les toca a ustedes
#yO QUIERO VER VENTAS CON CANTIDAD >3 Y TOTAL >600K
tablaOrdenada.query("cantidad > 3 and total >600000");

#VENTAS DE PRODUCTOS QUE CONTENGAN LA PALABRA CAMISA
queryOnce = tablaOrdenada[tablaOrdenada["producto"].str.contains("Camisa", case=False, na=False)]
#VENTAS DE VENDEDORES CUYO NOMBRE CONTIENE LA PALABRA JUAN
queryDoce = tablaOrdenada[tablaOrdenada["vendedor"].str.contains("Juan", case=False, na=False)]

# OBTENER LAS VENTAS CON PRECIO UNITARIO MAYOR AL PROMEDIO GENERAL
precio_promedio = tablaOrdenada["precioUnitario"].mean()
queryPrecioMayorPromedio = tablaOrdenada[tablaOrdenada["precioUnitario"] > precio_promedio]
print("Ventas con precio unitario mayor al promedio:")
print(queryPrecioMayorPromedio)

# OBTENER LAS VENTAS CON TOTAL MAYOR AL DOBLE DEL PRECIO UNITARIO
queryTotalMayorDoblePU = tablaOrdenada[tablaOrdenada["total"] > 2 * tablaOrdenada["precioUnitario"]]
print("Ventas con total mayor al doble del precio unitario:")
print(queryTotalMayorDoblePU)

# VENTAS DE TALLAS NUMERICAS (asumiendo tallas numericas son digitos)
queryTallasNumericas = tablaOrdenada[tablaOrdenada["talla"].astype(str).str.isdigit()]
print("Ventas de tallas numericas:")
print(queryTallasNumericas)

# VENTAS DE PANTALON O JEAN AJUSTADO CON CANTIDAD >= 2
queryPantalonJean2 = tablaOrdenada[(tablaOrdenada["producto"].str.contains("Pantalon|Jean ajustado", case=False, na=False)) & (tablaOrdenada["cantidad"] >= 2)]
print("Ventas de pantalon o jean ajustado con cantidad >= 2:")
print(queryPantalonJean2)

# VENTAS >400K Y TALLA NO NUMERICA
queryVentas400kTallaNoNum = tablaOrdenada[(tablaOrdenada["total"] > 400000) & (~tablaOrdenada["talla"].astype(str).str.isdigit())]
print("Ventas >400K y talla no numerica:")
print(queryVentas400kTallaNoNum)

# VENTAS DE TODOS MENOS LAS DE RAUL
querySinRaul = tablaOrdenada[tablaOrdenada["vendedor"] != "Raul"]
print("Ventas de todos menos las de Raul:")
print(querySinRaul)

# VENTAS ORDENADAS POR TOTAL DESCENDENTE
queryOrdenTotalDesc = tablaOrdenada.sort_values(by="total", ascending=False)
print("Ventas ordenadas por total descendente:")
print(queryOrdenTotalDesc)


#GRAFICAS A GENERAR
#total de ventas por producto
generarBarra(tablaOrdenada, "producto", "total", "ventas totales por producto");
#total de ventas con cantidad >=3
filtroUno=tablaOrdenada.query("cantidad >= 3")
generarBarra(filtroUno, "producto", "total", "ventas mayores a 3 productos");
#total de ventas por vendedor
generarBarra(tablaOrdenada, "vendedor", "total", "Desempeño de vendedores en la tienda de san diego");

#total de ventas de productos caros (>400k)
filtroDos=tablaOrdenada.query("precioUnitario > 400000");
generarBarra(filtroDos, "producto", "total", "ventas de productos con precio unitario mayor a 400k"); 
#Graficar las ventas de enero 
filtroTres=tablaOrdenada.query("fecha >= '2025-01-01' and fecha <= '2025-01-31'")
generarBarra(filtroTres, "producto", "total", "ventas de enero");
# Graficar las ventas de jean ajustados por vendedor  
filtroCuatro=tablaOrdenada.query("producto=='Jean ajustado'")
generarBarra(filtroCuatro, "vendedor", "total", "ventas de jean ajustado por vendedor");
# Unidades vendidas de talla xl 
filtroCinco=tablaOrdenada.query("talla=='XL'")
generarBarra(filtroCinco, "producto", "cantidad", "unidades vendidas de talla XL");
# Ventas totales por dia de la semana
generarBarra(tablaOrdenada, "dia_semana", "total", "Ventas totales por dia de la semana");