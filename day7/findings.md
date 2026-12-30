# Day 7 findings

Name:
Mentor:

## Part 1: Requests and responses

| # | Method | URL | Status code | What came back (one line) |
|---|---|---|---|---|
| 1 | GET | `/products` |200 | all five products return successfully |
| 2 | GET | `/products?category=fashion` |200 |gives all fashion products |
| 3 | GET | `/products/P103` |200 |product details of cotton shirt |
| 4 | GET | `/products/p103` |200 |product details of cotton shirt |
| 5 | GET | `/products/P999` |404 | gives product not found |
| 6 | GET | `/price-table/P103?qty=3` |200 |gives 3 prices of product P103 |
| 7 | GET | `/price-table/P103?qty=three` |422 | gives 'qty' must be a number |
| 8 | POST | `/products/P106` | 201| New product added successfully |
| 9 | POST | `/products/P106` (again) |400| Product already exists |
| 10 | POST | `/products/P107` | 400| Required product details missing |
| 11 | PUT | `/products/P103` (full body) |200 |product P103 updated successfully |
| 12 | PUT | `/products/P103` (price only) | 400| Required product details missing |
| 13 | PATCH | `/products/P101` |200 |product price P101 updated successfully |
| 14 | DELETE | `/products/P106` |200 |product P106 deleted successfully |
| 15 | DELETE | `/products/P106` (again) |404 | gives product not found |

1. In request 2, is `category=fashion` a path parameter or a query parameter? How can you tell?
It is a query parameter because it is after the question mark(?)
2. Requests 8 and 9 send exactly the same thing. Why are the status codes different?
The first request added the product successfully  and the second request failed because the same product ID already existed
3. Requests 12 and 13 both send only a price. Why does one fail and the other work?
PUT needs all the product details but PATCH updates only the fields we send
4. Request 7 gives 422 and request 10 gives 400. Both are client mistakes. What's the difference between them?
422 means the input value has the wrong type and  400 means the request is missing required product details
5. What changed when you ran request 1 again after request 13?
 I understood the meaning of PUT, PATCH, DELETE, GET and  POST and I also understood what 200, 201,422, 400, and 404 mean
## Part 2: Inside a request and a response

1. In the **Curl** box of a POST request, write down the method, the URL, one header and the body.
---Method: POST
---URL: /products/P106
---Header: Content-Type: application/json
---Body: {"name": "Cotton Shirt", "price": 20, "category": "fashion"}

2. What is the first line of the `curl -i` output? What are its three parts?
---HTTP/1.1 200 OK
here  HTTP/1.1 is version , 200 is status code , OK is status message
3. What is the `content-type` of the response? What does it tell the client?
---Content-Type: application/json
   it tells the client that the response body is in JSON(JavaScript Object Notation) format ,json is a lightweight data exchange format.
4. What status code did `DELETE /products` give, and why?

5. Copy one line from the server's log and point out the method, the path and the status code.
It gave a 405 Method Not Allowed error bcz /products only supports the GET method, You can not delete the whole list using this(http://127.0.0.1:8000/products) URL. To delete a product you need to include its ID, like /products/{product_id}




6. In the browser's Network tab, what is the **Request Method** and **Status Code** of `/products/P103`?
7. `/products/P999` and `/productz` are both 404. Who wrote each message, and why are they different?

## Part 3: Exploring FastAPI

1. What does `--reload` do?
2. What is the difference between `/docs` and `/redoc`?
3. What is `/openapi.json`, and how is it related to `/docs`?
4. How does FastAPI decide whether a function parameter is a path parameter or a query parameter?
5. What happens if a query parameter has no default value and the URL doesn't include it? (Try `/search` with no `q` after you build Task 2.)
6. Write one thing you found in the FastAPI documentation that we didn't cover in class.
