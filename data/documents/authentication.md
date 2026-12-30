# Authentication

Authentication verifies the identity of a user before allowing access to protected resources.

## Login

Users must provide a valid username and password to log in.

## Access Tokens

After successful authentication, the server generates an access token.
The client sends this token with requests to protected endpoints.

## Token Expiration

Access tokens should have a limited lifetime.
When a token expires, the client must obtain a new token before accessing protected resources.

## Security

Passwords should never be stored as plain text.
They should be securely hashed before being stored in a database.
