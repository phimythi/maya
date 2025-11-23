%matplotlib inline
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

import sqlite3


#connection a la base sql lite
sqliteCon = sqlite3.connect(r'C:\tmp\FPA_FOD_20170508.sqlite')
cursor = sqliteCon.cursor()
#requete de la base fires
query_select_all = "SELECT * FROM Fires"
cursor.execute(query_select_all)
tablerows = cursor.fetchall()
print("Number of all rows: ", len(tablerows))
print("All rows in the table mytable: ")

#data frame df_fire de la table fires
df_fire = sql_query = pd.read_sql_query ("SELECT * FROM Fires" , sqliteCon)
#data frame df_fire1 du vol global par annee
df_fire1 = sql_query1 = pd.read_sql_query ("SELECT COUNT(*) AS VOL, STATE FROM Fires group by STATE" , sqliteCon)
                                           

print(df_fire.head(100))

sns.displot(df_fire['SOURCE_SYSTEM_TYPE']);

import folium
import json
import os
from folium import TileLayer
from folium.features import Choropleth, GeoJson


# getting the data
url = (
    "https://raw.githubusercontent.com/python-visualization/folium/master/examples/data"
)

#on charge le json des etats
state_geo = f"{url}/us-states.json"
#on charge le json des counties
state_geo_c = "C:/tmp/us-counties.json"











# je fais Choropleth des etats americains
mapusstate = folium.Map(location=[40, -95], zoom_start=4)
folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=df_fire1,
    columns=["STATE", "VOL"],
    key_on="feature.id",
    fill_color="YlGn",
    fill_opacity=0.7,
    line_opacity=.1,
    legend_name="Répartition des feux par état sur la période 1992 2015",
).add_to(mapusstate)

folium.LayerControl().add_to(mapusstate)

# je rajoute les feux de foret les plus importants de la periode

folium.Marker([61.9827,-157.0857],popup="INOWAK",icon=folium.Icon(color='red')).add_to(mapusstate)
folium.Marker([42.391894,-117.893687],popup="LONG DRAW",icon=folium.Icon(color='red')).add_to(mapusstate)
folium.Marker([33.60611111,-109.44972222],popup="WALLOW",icon=folium.Icon(color='red')).add_to(mapusstate)
folium.Marker([65.2663,-146.8858],popup="BOUNDARY",icon=folium.Icon(color='red')).add_to(mapusstate)
folium.Marker([64.7467,-149.5047],popup="MINTO FLATS SOUTH",icon=folium.Icon(color='red')).add_to(mapusstate)
folium.Marker([42.03888889,-123.91166667],popup="BISCUIT",icon=folium.Icon(color='orange')).add_to(mapusstate)
folium.Marker([66.3029,-149.8843],popup="DALL CITY",icon=folium.Icon(color='orange')).add_to(mapusstate)
folium.Marker([35.6678,-101.3708],popup="HWY 152",icon=folium.Icon(color='orange')).add_to(mapusstate)
folium.Marker([63.8163,-143.819],popup="BILLY CK",icon=folium.Icon(color='orange')).add_to(mapusstate)
folium.Marker([41.9733,-118.365],popup="HOLLOWAY",icon=folium.Icon(color='orange')).add_to(mapusstate)
folium.Marker([35.21666667,-100.93333333],popup="I-40",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([65.7467,-152.2315],popup="NORTH DAG",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([67.2071,-146.3702],popup="PINGO",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([42.0369,-115.1089],popup="MURPHY COMPLEX",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([63.566,-157.2024],popup="SIMELS 732",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([38.5756,-112.9731],popup="MILFORD FLAT",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([66.2236,-143.2572],popup="LITTLE BLACK ONE",icon=folium.Icon(color='green')).add_to(mapusstate) 
folium.Marker([66.9597,-145.346],popup="WINTER TRAILL",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([64.0163,-142.0023],popup="CHICKEN 1",icon=folium.Icon(color='green')).add_to(mapusstate)
folium.Marker([40.6153,-120.1153],popup="RUSH",icon=folium.Icon(color='green')).add_to(mapusstate)

# showmap

mapusstate

#je fais un df avec fichier du vol de pompiers par etats
df_job = pd.read_csv(r"C:\tmp\BDD_JOB_FIRE_1997_2015_BY_STATE.csv",sep = ',',)
#je filtre  sur les FireFighters
filt = ["FireFighters"]
df_job_filtre = df_job[df_job.OCC_TITLE.isin(filt)].copy()
#je groupe par moyenne annuelle
df_job_filtre_mean = df_job_filtre.groupby(["ST"])['TOT_EMP'].mean().reset_index()

# je fais Choropleth du nombre de pompier par états
mapFireFighters = folium.Map(location=[40, -95], zoom_start=4)
folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=df_job_filtre_mean,
    columns=["ST", "TOT_EMP"],
    key_on="feature.id",
    fill_color="RdPu",
    fill_opacity=0.7,
    line_opacity=.1,
    legend_name="Répartition moyenne des pompiers par état sur la période 1997 2015",
).add_to(mapFireFighters)


folium.LayerControl().add_to(mapFireFighters)
mapFireFighters


#je filtre  sur les Superviseurs

filt2 = ["First-LineSupervisorsofFireFightingandPreventionWorkers"]
df_job_filtre2 = df_job[df_job.OCC_TITLE.isin(filt2)].copy()
df_job_filtre_mean2 = df_job_filtre2.groupby(["ST"])['TOT_EMP'].mean().reset_index()


# je fais Choropleth du nombre de superviseurs par états
mapsupervisor = folium.Map(location=[40, -95], zoom_start=4)
folium.Choropleth(
    geo_data=state_geo,
    name="choropleth",
    data=df_job_filtre_mean2,
    columns=["ST", "TOT_EMP"],
    key_on="feature.id",
    fill_color="RdPu",
    fill_opacity=0.7,
    line_opacity=.1,
    legend_name="Répartition moyenne des effectifs de prévention par état sur la période 1997 2015",
).add_to(mapsupervisor)


folium.LayerControl().add_to(mapsupervisor)
mapsupervisor




#je constitue mon df en construisant la clé du gejson de county us
#je donne au code etat sa valeur numeriqe et je concatene avec le sips ainsi j'ai l id du county
#je groupe vol de feu et incendie sur la période
df_fire2 = sql_query2 = pd.read_sql_query      ("SELECT  (CASE "                                                 
" WHEN  STATE = 'AL' THEN '1' "
" WHEN  STATE = 'AK' THEN '2' "
" WHEN  STATE = 'AZ' THEN '4' "
" WHEN  STATE = 'AR' THEN '5' "
" WHEN  STATE = 'CA' THEN '6' "
" WHEN  STATE = 'CO' THEN '8' "
" WHEN  STATE = 'CT' THEN '9' "
" WHEN  STATE = 'DE' THEN '10' "
" WHEN  STATE = 'DC' THEN '11' "
" WHEN  STATE = 'FL' THEN '12' "
" WHEN  STATE = 'GA' THEN '13' "
" WHEN  STATE = 'HI' THEN '15' "
" WHEN  STATE = 'ID' THEN '16' "
" WHEN  STATE = 'IL' THEN '17' "
" WHEN  STATE = 'IN' THEN '18' "
" WHEN  STATE = 'IA' THEN '19' "
" WHEN  STATE = 'KS' THEN '20' "
" WHEN  STATE = 'KY' THEN '21' "
" WHEN  STATE = 'LA' THEN '22' "
" WHEN  STATE = 'ME' THEN '23' "
" WHEN  STATE = 'MD' THEN '24' "
" WHEN  STATE = 'MA' THEN '25' "
" WHEN  STATE = 'MI' THEN '26' "
" WHEN  STATE = 'MN' THEN '27' "
" WHEN  STATE = 'MS' THEN '28' "
" WHEN  STATE = 'MO' THEN '29' "
" WHEN  STATE = 'MT' THEN '30' "
" WHEN  STATE = 'NE' THEN '31' "
" WHEN  STATE = 'NV' THEN '32' "
" WHEN  STATE = 'NH' THEN '33' "
" WHEN  STATE = 'NJ' THEN '34' "
" WHEN  STATE = 'NM' THEN '35' "
" WHEN  STATE = 'NY' THEN '36' "
" WHEN  STATE = 'NC' THEN '37' "
" WHEN  STATE = 'ND' THEN '38' "
" WHEN  STATE = 'OH' THEN '39' "
" WHEN  STATE = 'OK' THEN '40' "
" WHEN  STATE = 'OR' THEN '41' "
" WHEN  STATE = 'PA' THEN '42' "
" WHEN  STATE = 'RI' THEN '44' "
" WHEN  STATE = 'SC' THEN '45' "
" WHEN  STATE = 'SD' THEN '46' "
" WHEN  STATE = 'TN' THEN '47' "
" WHEN  STATE = 'TX' THEN '48' "
" WHEN  STATE = 'UT' THEN '49' "
" WHEN  STATE = 'VT' THEN '50' "
" WHEN  STATE = 'VA' THEN '51' "
" WHEN  STATE = 'WA' THEN '53' "
" WHEN  STATE = 'WV' THEN '54' "
" WHEN  STATE = 'WI' THEN '55' "
" WHEN  STATE = 'WY' THEN '56' "
                                                 "END || FIPS_CODE)  AS COUNTY , "
                                                 "COUNT(*) AS VOL "
                                                 "FROM Fires "
                                                  "WHERE FIPS_CODE IS NOT NULL and STATE is not NULL "
                                                 "group by 1", 
                                           sqliteCon)


#Choropleth du nombre de feu par county us
mapuscounty = folium.Map(location=[40, -95], zoom_start=4)
folium.Choropleth(
    geo_data=state_geo_c,
    name="choropleth",
    data=df_fire2,
    columns=["COUNTY", "VOL"],
    key_on="feature.id",
    fill_color="YlGn",
    nan_fill_color="white",
    fill_opacity=0.7,
    line_opacity=.1,
    legend_name="Repartition des feux par comtés sur la periode",
).add_to(mapuscounty)


folium.LayerControl().add_to(mapuscounty)
mapuscounty


#je charge la base des especes brules par foret
df_species = pd.read_csv(r"C:\tmp\species.csv",sep = ';',)
print (df_species)



#je croise avec la base des feux
inner_merged_total = pd.merge(
 df_fire, df_species, on=["FIRE_NAME"]
)

import plotly.express as px
fig = px.pie(inner_merged_total,  names='SPECIES', )
fig.show()

