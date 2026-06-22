from database.DB_connect import DBConnect
from model.order import Order

from model.store import Store


class DAO():
    @staticmethod
    def getAllStores():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = ("SELECT distinct * from stores order by stores.store_name")

        cursor.execute(query)

        for row in cursor:
            results.append(Store(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getNodi(store_id):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query ="""select distinct o.*
                    from orders o 
                    join stores s on o.store_id = s.store_id and s.store_id=%s
                    """

        cursor.execute(query, (store_id, ))

        for row in cursor:
            results.append(Order(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getArchi(store_id, k):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct tab1.order_id as id1,tab2.order_id as id2, ((tab1.quantity+tab2.quantity)/(abs(DATEDIFF(tab1.order_date,tab2.order_date)))) as peso
from
	(select distinct o.*, sum(oi.quantity) as quantity
	from orders o 
	join stores s on o.store_id = s.store_id and s.store_id=%s
	join order_items oi on o.order_id=oi.order_id
	group by o.order_id) as tab1, 
	(select distinct o.*, sum(oi.quantity) as quantity
	from orders o 
	join stores s on o.store_id = s.store_id and s.store_id=%s
	join order_items oi on o.order_id=oi.order_id
	group by o.order_id) as tab2
where tab1.order_id<tab2.order_id and tab1.store_id=tab2.store_id and abs(DATEDIFF(tab1.order_date,tab2.order_date))<=%s and DATEDIFF(tab1.order_date,tab2.order_date) <> 0
group by tab1.order_id,tab2.order_id"""

        cursor.execute(query, (store_id, store_id, k))

        for row in cursor:
            results.append((row["id1"], row["id2"], row["peso"]))

        cursor.close()
        conn.close()
        return results

