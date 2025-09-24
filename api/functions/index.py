import db
import available_products
import clients
import products
import sale_items
import suppliers
import supplies
import depots
import sales
import supply_items
import json

def handler(event, context):
  ctx = event["requestContext"]["apiGateway"]["operationContext"]
  try:
    body = json.loads(event['body'])
  except:
    body = {}

  match ctx["command"]:
    # Clients
    case 'GetClients':
      return clients.get_clients(db.pool)
    case 'GetClient':
      return clients.get_client(db.pool, int(ctx["clientId"]))
    case 'WriteClient':
      return clients.write_client(db.pool, body["clientName"], body["clientPhone"])
    case 'UpdateClient':
      return clients.update_client(db.pool, int(ctx["clientId"]), body["clientName"], body["clientPhone"])
    case 'DeleteClient':
      return clients.delete_client(db.pool, int(ctx["clientId"]))

    # Products
    case 'GetProducts':
      return products.get_products(db.pool)
    case 'GetProduct':
      return products.get_product(db.pool, int(ctx["productId"]))
    case 'WriteProduct':
      return products.write_product(
        db.pool,
        body["supplierId"],
        body["productName"],
        body["measurementUnit"],
        float(body["productPrice"])
      )
    case 'UpdateProduct':
      return products.update_product(
        db.pool,
        int(ctx["productId"]),
        body["supplierId"],
        body["productName"],
        body["measurementUnit"],
        float(body["productPrice"])
      )
    case 'DeleteProduct':
      return products.delete_product(db.pool, int(ctx["productId"]))

    # Suppliers
    case 'GetSuppliers':
      return suppliers.get_suppliers(db.pool)
    case 'GetSupplier':
      return suppliers.get_supplier(db.pool, int(ctx["supplierId"]))
    case 'WriteSupplier':
      return suppliers.write_supplier(
        db.pool,
        body["supplierName"],
        body["supplierAddress"],
        body["supplierPhone"]
      )
    case 'UpdateSupplier':
      return suppliers.update_supplier(
        db.pool,
        int(ctx["supplierId"]),
        body["supplierName"],
        body["supplierAddress"],
        body["supplierPhone"]
      )
    case 'DeleteSupplier':
      return suppliers.delete_supplier(db.pool, int(ctx["supplierId"]))

    # Depots
    case 'GetDepots':
      return depots.get_depots(db.pool)
    case 'GetDepot':
      return depots.get_depot(db.pool, int(ctx["depotId"]))
    case 'WriteDepot':
      return depots.write_depot(db.pool, body["depotAddress"])
    case 'UpdateDepot':
      return depots.update_depot(db.pool, int(ctx["depotId"]), body["depotAddress"])
    case 'DeleteDepot':
      return depots.delete_depot(db.pool, int(ctx["depotId"]))

    # Sales
    case 'GetSales':
      return sales.get_sales(db.pool)
    case 'GetSale':
      return sales.get_sale(db.pool, int(ctx["saleId"]))
    case 'WriteSale':
      return sales.write_sale(
        db.pool,
        int(body["clientId"]),
        body["saleDate"],
        body["deliverDate"],
        float(body["totalValue"])
      )
    case 'UpdateSale':
      return sales.update_sale(
        db.pool,
        int(ctx["saleId"]),
        int(body["clientId"]),
        body["saleDate"],
        body["deliverDate"],
        float(body["totalValue"])
      )
    case 'DeleteSale':
      return sales.delete_sale(db.pool, int(ctx["saleId"]))

    # --- Available Products ---
    case 'GetAvailableProducts':
      return available_products.get_available_products(db.pool)
    case 'GetAvailableProduct':
      return available_products.get_available_product(db.pool, int(ctx["availableProductId"]))
    case 'WriteAvailableProduct':
      return available_products.write_available_product(
        db.pool,
        body["depotId"],
        body["productId"],
        body["quantity"]
      )
    case 'UpdateAvailableProduct':
      return available_products.update_available_product(
        db.pool,
        int(ctx["availableProductId"]),
        body["depotId"],
        body["productId"],
        body["quantity"]
      )
    case 'DeleteAvailableProduct':
      return available_products.delete_available_product(db.pool, int(ctx["availableProductId"]))

    # Supplies
    case "GetSupplies":
        return supplies.get_supplies(db.pool)
    case "GetSupply":
        return supplies.get_supply(db.pool, int(ctx["supplyId"]))
    case "WriteSupply":
        return supplies.write_supply(db.pool, body["supplierId"], body["depotId"], body["supplyDate"])
    case "UpdateSupply":
        return supplies.update_supply(db.pool, int(ctx["supplyId"]), body["supplierId"], body["depotId"], body["supplyDate"])
    case "DeleteSupply":
        return supplies.delete_supply(db.pool, int(ctx["supplyId"]))

    # Sale Items
    case "GetSaleItems":
        return sale_items.get_sale_items(db.pool)
    case "GetSaleItem":
        return sale_items.get_sale_item(db.pool, int(ctx["saleItemId"]))
    case "WriteSaleItem":
        return sale_items.write_sale_item(
            db.pool,
            body["saleId"],
            body["depotId"],
            body["productId"],
            body["quantity"]
        )
    case "UpdateSaleItem":
        return sale_items.update_sale_item(
            db.pool,
            int(ctx["saleItemId"]),
            body["saleId"],
            body["depotId"],
            body["productId"],
            body["quantity"]
        )
    case "DeleteSaleItem":
        return sale_items.delete_sale_item(db.pool, int(ctx["saleItemId"]))

    # Supply Items
    case "GetSupplyItems":
        return supply_items.get_supply_items(db.pool)
    case "GetSupplyItem":
        return supply_items.get_supply_item(db.pool, int(ctx["supplyItemId"]))
    case "WriteSupplyItem":
        return supply_items.write_supply_item(
            db.pool,
            body["supplyId"],
            body["productId"],
            body["quantity"]
        )
    case "UpdateSupplyItem":
        return supply_items.update_supply_item(
            db.pool,
            int(ctx["supplyItemId"]),
            body["supplyId"],
            body["productId"],
            body["quantity"]
        )
    case "DeleteSupplyItem":
        return supply_items.delete_supply_item(db.pool, int(ctx["supplyItemId"]))
