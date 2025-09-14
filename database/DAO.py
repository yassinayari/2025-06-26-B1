from database.DB_connect import DBConnect
from model.circuito import Circuito
from model.driverscore import DriverScore


class DAO():
    @staticmethod
    def getAllCircuits():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT * 
                    from circuits"""
        cursor.execute(query)

        res = []
        for row in cursor:
            res.append(Circuito(row["circuitId"],
                                row["circuitRef"],
                                row["name"],
                                row["location"],
                                row["country"],
                                row["lat"],
                                row["lng"],
                                row["alt"],
                                row["url"],
                                {}))

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getAllYears():
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """SELECT distinct r.year 
                        from races r 
                        order by r.year desc"""
        cursor.execute(query)

        res = []
        for row in cursor:
            res.append(row["year"])

        cursor.close()
        cnx.close()
        return res

    @staticmethod
    def getResultsCircuitByYear(id, year):
        cnx = DBConnect.get_connection()
        cursor = cnx.cursor(dictionary=True)
        query = """select re.driverId as id, re.`time` as time
                    FROM results re, races r
                    where r.circuitId = %s
                    and r.`year` = %s
                    and re.raceId = r.raceId 
                    """
        cursor.execute(query, (id, year))

        res = []
        for row in cursor:
            res.append(DriverScore(**row))

        cursor.close()
        cnx.close()
        return res