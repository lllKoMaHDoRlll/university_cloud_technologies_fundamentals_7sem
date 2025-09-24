import ydb


def get_supply_items(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM supply_items;"""
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows).replace("'", '"') + "}",
    }


def get_supply_item(pool, supply_item_id):
    result = pool.execute_with_retries(
        """
        DECLARE $supplyItemId AS Int16;

        SELECT
            *
        FROM supply_items
        WHERE id = $supplyItemId;
        """,
        {
            "$supplyItemId": (supply_item_id, ydb.PrimitiveType.Int16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows[0]).replace("'", '"') + "}",
    }


def write_supply_item(pool, supply_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $supplyId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        INSERT INTO supply_items (
            supply_id,
            product_id,
            quantity
        ) VALUES (
            $supplyId,
            $productId,
            $quantity
        );
        """,
        {
            "$supplyId": (supply_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def update_supply_item(pool, id, supply_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $supplyId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        UPDATE supply_items
        SET
            supply_id  = $supplyId,
            product_id = $productId,
            quantity   = $quantity
        WHERE id = $id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$supplyId": (supply_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def delete_supply_item(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM supply_items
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
