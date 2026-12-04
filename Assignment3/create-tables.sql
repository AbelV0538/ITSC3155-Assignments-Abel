USE sandwich_maker;

CREATE TABLE resources (
    item varchar(50),
    amount int
);

CREATE TABLE sandwiches (
    sandwich_size varchar(50),
    price decimal(5,2)
);

CREATE TABLE recipes (
    sandwich_size varchar(50),
    item varchar(50),
    amount int
);
