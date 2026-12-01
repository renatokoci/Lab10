from database.DB_connect import DBConnect
from model.filiale import Filiale

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None

        cursor = cnx.cursor(dictionary = True)
        query = "SELECT * FROM filiale"
        result = {}
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(
                    id = row["id"],
                    codice = row["codice"],
                    nome = row["nome"],
                    citta = row["citta"],
                    provincia = row["provincia"],
                    latitudine = float(row["latitudine"]),
                    longitudine = float(row["longitudine"])
                )
                result[filiale.id] = filiale
        except Exception as e:
            print(e)
        finally:
            cursor.close()
            cnx.close()

        return result


    @staticmethod
    def get_collegamenti():
        cnx = DBConnect.get_connection()
        if cnx is None:
            return None
        cursor = cnx.cursor(dictionary = True)
        query = ("SELECT LEAST(id_filiale_origine, id_filiale_destinazione) AS f1, GREATEST(id_filiale_origine, id_filiale_destinazione) AS f2, AVG(importo) AS media  "
                 "FROM bonifico "
                 "WHERE id_filiale_origine != id_filiale_destinazione "
                 "GROUP BY f1,f2")
        result = []
        try:
            cursor.execute(query)
            for row in cursor:
                result.append((row["f1"], row["f2"], float(row["media"])))
        except Exception as e:
            print(e)
        finally:
            cursor.close()
            cnx.close()
        return result