import ydb


def get_supplies(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM supplies;"""
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows).replace("'", '"') + "}",
    }


def get_supply(pool, supply_id):
    result = pool.execute_with_retries(
        """
        DECLARE $supplyId AS Int16;

        SELECT
            *
        FROM supplies
        WHERE id = $supplyId;
        """,
        {
            "$supplyId": (supply_id, ydb.PrimitiveType.Int16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows[0]).replace("'", '"') + "}",
    }


def write_supply(pool, supplier_id, depot_id, supply_date):
    result = pool.execute_with_retries(
        """
        DECLARE $supplierId AS Int16;
        DECLARE $depotId AS Int16;
        DECLARE $supplyDate AS Datetime;

        INSERT INTO supplies (
            supplier_id,
            depot_id,
            supply_date
        ) VALUES (
            $supplierId,
            $depotId,
            $supplyDate
        );
        """,
        {
            "$supplierId": (supplier_id, ydb.PrimitiveType.Int16),
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$supplyDate": (supply_date, ydb.PrimitiveType.Datetime),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def update_supply(pool, id, supplier_id, depot_id, supply_date):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $supplierId AS Int16;
        DECLARE $depotId AS Int16;
        DECLARE $supplyDate AS Datetime;

        UPDATE supplies
        SET
            supplier_id = $supplierId,
            depot_id = $depotId,
            supply_date = $supplyDate
        WHERE id = $id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$supplierId": (supplier_id, ydb.PrimitiveType.Int16),
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$supplyDate": (supply_date, ydb.PrimitiveType.Datetime),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def delete_supply(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM supplies
        WHERE id = $id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }
