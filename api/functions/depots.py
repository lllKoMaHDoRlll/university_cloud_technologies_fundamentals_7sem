import ydb

def get_depots(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM depots;"""
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows).replace('\'', '\"') + '}',
    }

def get_depot(pool, depot_id):
    result = pool.execute_with_retries(
        """
        DECLARE $depotId AS Int16;

        SELECT
            *
        FROM depots
        WHERE id = $depotId;
        """,
        {
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
        }
    )
    return {
        'statusCode': 200,
        'body': '{"data": ' + str(result[0].rows[0]).replace('\'', '\"') + '}',
    }

def write_depot(pool, address):
    result = pool.execute_with_retries(
        """
        DECLARE $address AS Utf8;

        INSERT INTO
            depots
            (
                address
            )
        VALUES
            (
                $address
            );
        """,
        {
            "$address": (address, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def update_depot(pool, id, address):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $address AS Utf8;

        UPDATE
            depots
        SET
            address=$address
        WHERE
            id=$id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$address": (address, ydb.PrimitiveType.Utf8),
        }
    )

    return {
        'statusCode': 200,
        'body': '{"data": 1}',
    }

def delete_depot(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM
            depots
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
