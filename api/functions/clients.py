import ydb

def get_clients(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM clients;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace('\'', '\"') + '}',
    }

def get_client(pool, client_id):
    result = pool.execute_with_retries(
        """
        DECLARE $clientId AS Int16;

        SELECT
            *
        FROM clients
        WHERE id = $clientId;
        """,
        {
            "$clientId": (client_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace('\'', '\"') + '}',
    }

def write_client(pool, name, phone):
    result = pool.execute_with_retries(
        """
        DECLARE $name AS Utf8;
        DECLARE $phone AS Utf8;

        INSERT INTO
            clients
            (
                name,
                phone
            )
        VALUES
            (
                $name,
                $phone
            );
        """,
        {
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$phone": (phone, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def update_client(pool, id, name, phone):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $name AS Utf8;
        DECLARE $phone AS Utf8;

        UPDATE
            clients
        SET
            name=$name,
            phone=$phone
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$name": (name, ydb.PrimitiveType.Utf8),
            "$phone": (phone, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def delete_client(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            clients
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
