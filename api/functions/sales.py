import ydb


def get_sales(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM sales;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace("'", '"') + '}',
    }


def get_sale(pool, sale_id):
    result = pool.execute_with_retries(
        """
        DECLARE $saleId AS Int16;

        SELECT
            *
        FROM sales
        WHERE id = $saleId;
        """,
        {
            "$saleId": (sale_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace("'", '"') + '}',
    }


def write_sale(pool, client_id, sale_date, deliver_date, total_value):
    result = pool.execute_with_retries(
        """
        DECLARE $clientId AS Int16;
        DECLARE $saleDate AS Datetime;
        DECLARE $deliverDate AS Datetime;
        DECLARE $totalValue AS Float;

        INSERT INTO
            sales
            (
                client_id,
                sale_date,
                deliver_date,
                total_value
            )
        VALUES
            (
                $clientId,
                $saleDate,
                $deliverDate,
                $totalValue
            );
        """,
        {
            "$clientId": (client_id, ydb.PrimitiveType.Int16),
            "$saleDate": (sale_date, ydb.PrimitiveType.Datetime),
            "$deliverDate": (deliver_date, ydb.PrimitiveType.Datetime),
            "$totalValue": (total_value, ydb.PrimitiveType.Float),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }


def update_sale(pool, id, client_id, sale_date, deliver_date, total_value):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $clientId AS Int16;
        DECLARE $saleDate AS Datetime;
        DECLARE $deliverDate AS Datetime;
        DECLARE $totalValue AS Float;

        UPDATE
            sales
        SET
            client_id=$clientId,
            sale_date=$saleDate,
            deliver_date=$deliverDate,
            total_value=$totalValue
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$clientId": (client_id, ydb.PrimitiveType.Int16),
            "$saleDate": (sale_date, ydb.PrimitiveType.Datetime),
            "$deliverDate": (deliver_date, ydb.PrimitiveType.Datetime),
            "$totalValue": (total_value, ydb.PrimitiveType.Float),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }


def delete_sale(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            sales
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }
