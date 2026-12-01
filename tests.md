# TESTS.md

## Test 1: empty database
- Given: when the database is empty,the database has no listings  
- When: I send GET request(GET/listings) 
- Then: I get the status 200 and it returns empty list 

## Test 2: a listing that exists
- Given: a database exists with listing ids from 1 upto 3
- When: i send GET request(GET/listings/2) 
- Then: I get status 200 ok,with listing fields(title,location,url)

## Test 3: a listing that doesn't exist
- Given: app is running and database has 3 listings
- When: i send GET request with an id 999
- Then: i get status 404,because it is not created

## Test 4: an id that isn't a number
- Given: app is running and database has three listings with id in integers
- When: i send GET request with id that is not a number like 'bnnc'
- Then: I get status 422,invalid request 

## Test 5: your own choice
- Given:app is running with 2 endpoints and both endpoints have GET method
- When: i send POST request 
- Then: I get status 405,the path only exists for GET
