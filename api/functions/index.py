import db
import clients
import products
import suppliers
import depots
import sales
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
