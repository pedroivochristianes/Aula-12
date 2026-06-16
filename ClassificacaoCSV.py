import pandas as pd

df = pd.read_csv("ClassicDisco.csv")



# Track
# df[track].to_csv("trackqualitativastring.csv", index=False)


df["Track"].to_csv("TackQualitativaString.csv", index=False)

df["Tempo"].to_csv("TempoQuantitativoFloat.csv", index=False)

df["Popularity"].to_csv("PopularityQuantitativoInt.csv", index=False)

#pd.set_option("display.max_rows", None) #mostrar todas as linhas. para que todo o bloco de código trabalhe desta forma 

#with pd.option_context("display.max_rows", None): #mostrar todas as linhas. para que trabalhe dessa forma apenas nesse bloco de código
 #   print(df.value_counts("Artist"))

#print(df.value_counts("Artist")) #contar os valores 



#print(df["Popularity"].mean()) # faz a média aritimética de todos os valores da coluna indicada. Quantitativo 


#Metodo para verificar a media da Coluna(Serie) Popularity De somente linhas aonde o valor da coluna Artist é Voyage
#Ou seja a media aritmetica so puxara linhas que possuem o valor Voyage Tambem
Vayage = df[df["Artist"] == "Voyage" ]["Popularity"].mean() # calcula a média de pupularidade do artista voyage. 
print(Vayage)
