import ydb

def get_products(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM products;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace('\'', '\"') + '}',
    }

def get_product(pool, product_id):
    result = pool.execute_with_retries(
        """
        DECLARE $productId AS Int16;

        SELECT
            *
        FROM products
        WHERE id = $productId;
        """,
        {
            "$productId": (product_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace('\'', '\"') + '}',
    }

def write_product(pool, supplier_id, name, measurement_unit, price):
    result = pool.execute_with_retries(
        """
        DECLARE $supplierId AS Int16;
        DECLARE $name AS Utf8;
        DECLARE $measurementUnit AS Utf8;
        DECLARE $price AS Float;

        INSERT INTO
            products
            (
                supplier_id,
                name,
                measurement_unit,
                price
            )
        VALUES
            (
                $supplierId,
                $name,
                $measurementUnit,
                $price
            );
        """,
        {
            "$supplierId": (supplier_id, ydb.PrimitiveType.Int16),
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$measurementUnit": (measurement_unit, ydb.PrimitiveType.Utf8),
            "$price": (price, ydb.PrimitiveType.Float),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def update_product(pool, id, supplier_id, name, measurement_unit, price):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $supplierId AS Int16;
        DECLARE $name AS Utf8;
        DECLARE $measurementUnit AS Utf8;
        DECLARE $price AS Float;

        UPDATE
            products
        SET
            supplier_id=$supplierId,
            name=$name,
            measurement_unit=$measurementUnit,
            price=$price
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$supplierId": (supplier_id, ydb.PrimitiveType.Int16),
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$measurementUnit": (measurement_unit, ydb.PrimitiveType.Utf8),
            "$price": (price, ydb.PrimitiveType.Float),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def delete_product(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            products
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
