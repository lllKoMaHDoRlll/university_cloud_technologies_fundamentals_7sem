import ydb


def get_sale_items(pool):
    result = pool.execute_with_retries(
        """SELECT * FROM sale_items;"""
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows).replace("'", '"') + "}",
    }


def get_sale_item(pool, sale_item_id):
    result = pool.execute_with_retries(
        """
        DECLARE $saleItemId AS Int16;

        SELECT
            *
        FROM sale_items
        WHERE id = $saleItemId;
        """,
        {
            "$saleItemId": (sale_item_id, ydb.PrimitiveType.Int16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": ' + str(result[0].rows[0]).replace("'", '"') + "}",
    }


def write_sale_item(pool, sale_id, depot_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $saleId AS Int16;
        DECLARE $depotId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        INSERT INTO sale_items (
            sale_id,
            depot_id,
            product_id,
            quantity
        ) VALUES (
            $saleId,
            $depotId,
            $productId,
            $quantity
        );
        """,
        {
            "$saleId": (sale_id, ydb.PrimitiveType.Int16),
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def update_sale_item(pool, id, sale_id, depot_id, product_id, quantity):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;
        DECLARE $saleId AS Int16;
        DECLARE $depotId AS Int16;
        DECLARE $productId AS Int16;
        DECLARE $quantity AS Uint16;

        UPDATE sale_items
        SET
            sale_id   = $saleId,
            depot_id  = $depotId,
            product_id= $productId,
            quantity  = $quantity
        WHERE id = $id;
        """,
        {
            "$id": (id, ydb.PrimitiveType.Int16),
            "$saleId": (sale_id, ydb.PrimitiveType.Int16),
            "$depotId": (depot_id, ydb.PrimitiveType.Int16),
            "$productId": (product_id, ydb.PrimitiveType.Int16),
            "$quantity": (quantity, ydb.PrimitiveType.Uint16),
        },
    )
    return {
        "statusCode": 200,
        "body": '{"data": 1}',
    }


def delete_sale_item(pool, id):
    result = pool.execute_with_retries(
        """
        DECLARE $id AS Int16;

        DELETE FROM sale_items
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
