from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any


Tableau = list[list[Any]]


def nettoyer_fichier(fichier_brute: str, fichier_csv_sql: str) -> Tableau:
  donnes_propre: Tableau = []
  
  jeu_deja_existe: list[str] = []

  fich_brute = open(fichier_brute, "r", encoding="utf-8")
  lignes = fich_brute.readlines()
  fich_brute.close()

  entete = lignes[0].strip().split(",") # Entete - les lignes avec les titres des colonnes
  donnes_propre.append(entete) #stockons dans la liste avec les donnees propres

  for i in range(1, len(lignes)): # On skippe l'entete
    ligne_brute = lignes[i].strip()
    if ligne_brute != "":
      colonnes = ligne_brute.split(",")
      if len(colonnes) == 11: # Pour s'assurer qu'il y a 12 colonnes
        try: # 
          rank: int = int(colonnes[0].strip())
          name: str = colonnes[1].strip()
          platform: str = colonnes[2].strip().upper()
          
          year_str = colonnes[3].strip()

          if year_str == "N/A" or not year_str.isnumeric():
              year = None
          else:
              year = int(year_str)

          genre: str = colonnes[4].strip().capitalize()
          publisher = colonnes[5].strip()
          if publisher == "N/A" or publisher == "":
            publisher = None

          
          na_sales: Decimal = Decimal(colonnes[6].strip()).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP) # Quantize pour prendre 2 dernieres nombres apres la virgule
          eu_sales: Decimal = Decimal(colonnes[7].strip()).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
          jp_sales: Decimal = Decimal(colonnes[8].strip()).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
          other_sales: Decimal = Decimal(colonnes[9].strip()).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
          global_sales: Decimal = Decimal(colonnes[10].strip()).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
          cle_unique: str = name + "_" + platform
          if cle_unique in jeu_deja_existe:
            continue
          jeu_deja_existe.append(cle_unique)

          ligne_propre: list[Any] = [rank,name,platform,year,genre,publisher,na_sales,eu_sales,jp_sales,other_sales,global_sales]
          donnes_propre.append(ligne_propre)

        except (ValueError, InvalidOperation):
          continue

  fich_sql = open(fichier_csv_sql, "w", encoding="utf-8")

  for ligne in donnes_propre: # Parcourir la liste Python deja faits et inserter dans un autre fichier ligne par ligne
      for i in range(len(ligne)):
          fich_sql.write(str(ligne[i]))
          if i < len(ligne) - 1:
              fich_sql.write(",")

      fich_sql.write("\n")

  fich_sql.close()
  return donnes_propre


if __name__ == "__main__":
  donnes = nettoyer_fichier("vgsales.csv", "vgsales_clean_sql.csv")
  print("Nombre de jeux propres conservés :", len(donnes) - 1)