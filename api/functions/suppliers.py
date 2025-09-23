import ydb

def get_suppliers(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM suppliers;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace('\'', '\"') + '}',
    }

def get_supplier(pool, supplier_id):
    result = pool.execute_with_retries(
        """
        DECLARE $supplierId AS Int16;

        SELECT
            *
        FROM suppliers
        WHERE id = $supplierId;
        """,
        {
            "$supplierId": (supplier_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace('\'', '\"') + '}',
    }

def write_supplier(pool, name, address, phone):
    result = pool.execute_with_retries(
        """
        DECLARE $name AS Utf8;
        DECLARE $address AS Utf8;
        DECLARE $phone AS Utf8;

        INSERT INTO
            suppliers
            (
                name,
                address,
                phone
            )
        VALUES
            (
                $name,
                $address,
                $phone
            );
        """,
        {
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$address": (address, ydb.PrimitiveType.Utf8),
            "$phone": (phone, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def update_supplier(pool, id, name, address, phone):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $name AS Utf8;
        DECLARE $address AS Utf8;
        DECLARE $phone AS Utf8;

        UPDATE
            suppliers
        SET
            name=$name,
            address=$address,
            phone=$phone
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$address": (address, ydb.PrimitiveType.Utf8),
            "$phone": (phone, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def delete_supplier(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            suppliers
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
