CREATE TABLE accounts (
    id                                  SERIAL PRIMARY KEY,
    balance                             NUMERIC(10, 2) NOT NULL
);

CREATE TABLE users (
    id                                  SERIAL PRIMARY KEY,
    username                            VARCHAR(255) NOT NULL UNIQUE,
    password                            TEXT NOT NULL,
    account_id                          INT NOT NULL UNIQUE,

    FOREIGN KEY (account_id)            REFERENCES accounts(id)
);

CREATE TABLE transactions (
    id                                  SERIAL PRIMARY KEY,
    debitedAccountId                    INT NOT NULL,
    creditedAccountId                   INT NOT NULL,
    value                               NUMERIC(10, 2) NOT NULL,
    created_at                          TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (debitedAccountId)      REFERENCES accounts(id),
    FOREIGN KEY (creditedAccountId)     REFERENCES accounts(id)
);