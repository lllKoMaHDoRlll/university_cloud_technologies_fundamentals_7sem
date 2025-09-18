CREATE TABLE sales (
    id           Serial2,
    client_id    Int16,
    sale_date    Datetime,
    deliver_date Datetime,
    total_value  Float,

    PRIMARY KEY(id)
);
