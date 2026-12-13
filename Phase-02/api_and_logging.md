# **Calling REST APIs and Logging in Python**

These are two important concepts in Python development:

1. **REST APIs:** How Python communicates with external applications and services to send or receive data.
2. **Logging:** How Python records application activities, warnings and errors instead of relying on `print()` statements.

## **1. What is a REST API?**

REST stands for **Representational State Transfer**.

An API (Application Programming Interface) allows two applications to communicate with each other.

A REST API allows applications to exchange data over HTTP.

For example, imagine you have a weather application. It needs weather information from a weather service.

The process is:

1. Python sends a request to the weather API.
2. The API processes the request.
3. The API sends a response.
4. Python reads and processes the returned data.

### **HTTP methods**

REST APIs commonly use these HTTP methods:

| Method | Purpose               | Example                       |
| ------ | --------------------- | ----------------------------- |
| GET    | Retrieve data         | Get customer details          |
| POST   | Create new data       | Add a new customer            |
| PUT    | Replace existing data | Update entire customer record |
| PATCH  | Partially update data | Update customer email         |
| DELETE | Delete data           | Delete a customer             |

For example, suppose an API provides customer information:

```
https://api.example.com/customers
```

- GET retrieves customers.
- POST creates a customer.
- PUT updates a customer.
- DELETE removes a customer.

## **2. Calling REST APIs using Python**

Python commonly uses the `requests` library to communicate with REST APIs.

Install it:

```
pip install requests
```

### **GET request – Retrieving data**

Let's use a free testing API:

```
import requestsurl = "https://jsonplaceholder.typicode.com/users"response = requests.get(url)print(response.status_code)print(response.json())
```

Explanation:

- `requests.get()` sends an HTTP GET request.
- `response` contains the server's response.
- `response.status_code` gives the HTTP status code.
- `response.json()` converts the JSON response into Python objects (usually a list or dictionary).

Common HTTP status codes:

| Status code | Meaning                                           |
| ----------- | ------------------------------------------------- |
| 200         | OK – Request successful                           |
| 201         | Created – Resource created                        |
| 400         | Bad Request                                       |
| 401         | Unauthorized – Authentication required or invalid |
| 403         | Forbidden – Access not allowed                    |
| 404         | Not Found                                         |
| 500         | Internal Server Error                             |

### **Extracting specific data**

The API returns a list of users. You can access individual records.

```
import requestsurl = "https://jsonplaceholder.typicode.com/users"response = requests.get(url)users = response.json()for user in users:    print(user["name"], user["email"])
```

### **POST request – Sending data**

Suppose you want to create a new user.

```
import requestsurl = "https://jsonplaceholder.typicode.com/users"data = {    "name": "Haresh",    "email": "haresh@example.com"}response = requests.post(url, json=data)print(response.status_code)print(response.json())
```

Here:

- `data` contains the information to send.
- `json=data` automatically converts the Python dictionary into JSON and sends it in the request body.
- The API returns a response indicating the result.

### **PUT and PATCH requests**

**PUT – Replace existing information**

```
import requestsurl = "https://jsonplaceholder.typicode.com/users/1"data = {    "name": "Haresh",    "email": "new@example.com"}response = requests.put(url, json=data)print(response.status_code)
```

**PATCH – Update only selected information**

```
import requestsurl = "https://jsonplaceholder.typicode.com/users/1"data = {    "email": "new@example.com"}response = requests.patch(url, json=data)print(response.status_code)
```

### **DELETE request**

```
import requestsurl = "https://jsonplaceholder.typicode.com/users/1"response = requests.delete(url)print(response.status_code)
```

This sends a request to delete the user with ID 1. The testing API simulates these operations; it does not permanently modify a real customer database.

## **3. Handling API errors and timeouts**

API requests can fail for different reasons:

- Server is unavailable.
- Internet connection is lost.
- API returns an error.
- Request takes too long.
- Response contains invalid JSON.

We should handle these situations rather than allowing the program to crash unexpectedly.

```
import requestsurl = "https://jsonplaceholder.typicode.com/users"try:    response = requests.get(url, timeout=10)    response.raise_for_status()    users = response.json()    print(users)except requests.exceptions.Timeout:    print("Request timed out")except requests.exceptions.HTTPError as e:    print("HTTP error:", e)except requests.exceptions.RequestException as e:    print("Request failed:", e)
```

Important concepts:

- `timeout=10`: Wait at most 10 seconds for the request to complete under the applicable timeout conditions.
- `raise_for_status()`: Raises an HTTP error for unsuccessful HTTP status codes (4xx and 5xx).
- `RequestException`: Base exception covering many request-related errors.

## **4. What is Logging in Python?**

Logging means recording what happens while a program runs.

For example, imagine your Python application downloads customer data from an API.

You may want to know:

- When did the application start?
- Was the API request successful?
- How many records were downloaded?
- Did an error occur?
- When did the application finish?

You could use `print()` statements, but they are not ideal for maintaining real applications.

Python provides a built-in module called `logging`.

### **print() vs logging**

**Using print():**

```
print("Application started")print("API request successful")print("Error occurred")
```

**Using logging:**

```
import logginglogging.basicConfig(level=logging.INFO)logging.info("Application started")logging.info("API request successful")logging.error("Error occurred")
```

Output:

```
INFO:root:Application started
INFO:root:API request successful
ERROR:root:Error occurred
```

Logging provides timestamps, severity levels, configurable output destinations and more control than print statements.

## **5. Logging levels**

Python provides five commonly used logging levels.

| Level    | Purpose                                                   |
| -------- | --------------------------------------------------------- |
| DEBUG    | Detailed information useful for debugging                 |
| INFO     | Normal application activities                             |
| WARNING  | Something unexpected happened, but execution can continue |
| ERROR    | An operation failed                                       |
| CRITICAL | A serious failure that may stop the application           |

Example:

```
import logginglogging.basicConfig(level=logging.DEBUG)logging.debug("Checking API configuration")logging.info("Application started")logging.warning("API response is taking longer than expected")logging.error("Failed to retrieve customer data")logging.critical("Application cannot continue")
```

**Important:** Logging levels have an order:

`DEBUG < INFO < WARNING < ERROR < CRITICAL`

If you configure `level=logging.INFO`, DEBUG messages will not be displayed. INFO and higher levels will be displayed.

## **6. Saving logs into a file**

In real applications, logs are often saved in files instead of only displaying them in the terminal.

```
import logginglogging.basicConfig(    filename="app.log",    level=logging.INFO,    format="%(asctime)s - %(levelname)s - %(message)s")logging.info("Application started")logging.warning("Low memory available")logging.error("API request failed")
```

This creates an `app.log` file.

Example contents:

```
2026-12-13 10:30:00 - INFO - Application started
2026-12-13 10:30:05 - WARNING - Low memory available
2026-12-13 10:30:10 - ERROR - API request failed
```

Understanding the format:

- `%(asctime)s` – Date and time.
- `%(levelname)s` – Logging level.
- `%(message)s` – Actual log message.

## **7. Logging exceptions properly**

When an exception occurs, it is useful to record the actual error and traceback.

```
import logginglogging.basicConfig(    filename="app.log",    level=logging.INFO)try:    result = 10 / 0except Exception:    logging.exception("An error occurred")
```

`logging.exception()` automatically includes the exception details and traceback. It should be called inside an exception handler.

This helps developers understand exactly where an error occurred.

## **8. Combining REST API calls and logging**

Let's combine both concepts into one small example.

The program retrieves users from an API and records its activities.

```
import requestsimport logginglogging.basicConfig(    filename="app.log",    level=logging.INFO,    format="%(asctime)s - %(levelname)s - %(message)s")def fetch_users():    logging.info("Starting API request")    try:        url = "https://jsonplaceholder.typicode.com/users"        response = requests.get(url, timeout=10)        response.raise_for_status()        users = response.json()        logging.info("Successfully retrieved %d users", len(users))        return users    except requests.exceptions.RequestException:        logging.exception("Failed to retrieve users")        return []users = fetch_users()print(users)
```

Notice this difference:

```
logging.info("Successfully retrieved %d users", len(users))
```

This uses logging's built-in message formatting. It avoids manually constructing the message and is generally preferred over using an f-string in logging calls.

Also, we use `print(users)` here only to display the returned data. In a real application, you would usually process the data or send it to another system.

## **9. Important concepts to remember**

| Concept               | Meaning                                      |
| --------------------- | -------------------------------------------- |
| REST API              | Allows applications to communicate over HTTP |
| HTTP methods          | GET, POST, PUT, PATCH, DELETE                |
| Status code           | Indicates the result of an HTTP request      |
| `requests`            | Python library for making HTTP requests      |
| `response.json()`     | Converts a JSON response into Python data    |
| `raise_for_status()`  | Raises an exception for HTTP error responses |
| Logging               | Records application activities               |
| Logging levels        | DEBUG, INFO, WARNING, ERROR, CRITICAL        |
| `logging.exception()` | Records an exception with traceback          |
| `app.log`             | A file used to store application logs        |

**One important distinction:** `print()` displays information to the console, whereas logging records application events in a controlled way. Logging can be configured to write to files, the console, or other destinations.

