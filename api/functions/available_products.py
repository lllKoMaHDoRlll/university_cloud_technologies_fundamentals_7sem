import ydb


def get_available_products(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM available_products;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace("'", '"') + '}',
    }


def get_available_product(pool, available_product_id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        SELECT
            *
        FROM available_products
        WHERE id = $id;
        """,
        {
            "$id": (available_product_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace("'", '"') + '}',
    }


def write_available_product(pool, depot_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $depotId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        INSERT INTO
            available_products
            (
                depot_id,
                product_id,
                quantity
            )
        VALUES
            (
                $depotId,
                $productId,
                $quantity
            );
        """,
        {
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }


def update_available_product(pool, id, depot_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $depotId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        UPDATE
            available_products
        SET
            depot_id=$depotId,
            product_id=$productId,
            quantity=$quantity
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }


def delete_available_product(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            available_products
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
