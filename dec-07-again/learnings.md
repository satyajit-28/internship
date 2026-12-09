1. Why do we need authentication?
you have 3 types of users -
    patient
    doctor
    admin

suppose patient wants to book an appointment
without authentication, anyone who knows your API endpoint might be able to access it.

How does Django know who is making request?
So we need an mechnism to identify the user making the request
Thats where authentication comes in.

What is authentication?
verifying the identoty of a user
For example:
- User enters email and password.
- Django checks whether the credentials are correct.
- If correct, Django allows the user to log in.

2. What is JWT?
- stands for JSON Web Token
- it is a small digital token used to securely transfer information between a client and a server
- is like a temporary digital card that user sends with API requests to prove that they are authenticated.

    - you log in to your hostpital application
    - django verifies your email and password
    - django generates a JWT token
    - your application stores that token
    - whenerver you access a protected API, your application sends the token
    - Django checks the token and allows or rejects the request
You dont need to send your password with every request

3. How does JWT authentication work?

JWT authentication flow
1. user login 
user sends email and password to django
2. credential verification
django checks whether the user exists and the password is correct
3. token generation
django generates two tokens
    - Access token
    - Refresh token
4. client stores tokens
applicatiopn stores the tokens securely
5. user requests protected API
client send the access token
6. django verifies token
if token is valid django allows access. otherwise it rejects the request

4. What are Access Token and Refresh Token?
    1. Access Token
        - used to access protected APIs
        - eg patient wnats to see their appointments
        - the access token might expire after 5 minutes

    2. Refresh Token
        - used to generate new access token when old access token expires
        - eg the patients access token expires, but they dont need to enter their password again immediaetly
        - they can use their valid refresh token to get a new access token 

5. What happens inside a JWT?
    JWT has 3 parts -->
    xxxxx.yyyyy.zzzzz
    these 3 parts are ->
        1. Header
            contains info about the token type 
        2. payload
            contains user ID and token expiry
        3. signature
            used to verify that the token has not been modified

6. How to implement JWT in Django REST Framework

- commonly used package is simple JWT
Step 1: Install the package
    - install
    - pip install djangorestframework-simplejwt

Step 2: Configure settings.py
    add JWT authentication to your REST framework configuration
    REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ],

    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}

- JWTAuthentication tells Django to authenticate requests using JWT tokens.
- IsAuthenticated means users must be authenticated to access APIs by default

Step 3: Configure JWT token settings
in settings.py you can configure token expiry
from datetime import timedelta

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=5),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
}

Step 4: Configure URLs
add this code to your projects main urls.py
from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

urlpatterns = [
    path(
        "api/token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair"
    ),

    path(
        "api/token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh"
    ),

    path(
        "api/token/verify/",
        TokenVerifyView.as_view(),
        name="token_verify"
    ),
]

now you have 3 endpoints

Endpoint	        Purpose
/api/token/	        Login and obtain tokens
/api/token/refresh/	Generate a new access token
/api/token/verify/	Verify a token

Step 5: Test login using Postman

Web Authentication
1. Basic Authentication
    username and password are sent with every request
2. Session-Based Authentication
    server stores login session info and gives the browser a session ID
    by default in django
    step 1- patient logs in
    patient sends email and password
    step 2- django verifies credentials
    if correct, django creates a session on the server
    step 3- django generates a session ID
    sessionid = abc123xyz
    browser receives this session id in cookie
    step 4 - patient makes another request
    the beowser automatically sends the session cookie
    step 5 - django checks the session
3. Token-Based 
    server issues a token that the client sends with requests
4. JWT
    standerdized token format that carries signed claims and can be verified by the server

OTP and Email Verification 
- OTP and email verification are related, but they are not exactly the same thing
- email verification confirms that the user can access the email address they privided
- OTP is a temporary code used to verify that the user has access to that email

1. Why do we need OTP and email verification?
imagine a patient registers in your hospital application
but you want to verify that the email is exist or not
or the email id is of another persons

becoz of this your application might create an account with an email address that the user cannnot access

This creates problems sunch as ->
    1. user cannnot receive appointment notification
    2. user cannot recieve password reset emails
    3. someone could register using another person`s email address
    4. your database may contain unverified email address

solution for this is 
    before acctivating the account send an OTP to the provided address and ask the user want to verify it

What is OTP?
stands for one time password
temporary numeric or alphanumeric code generated by the application

flow - 
application sends the email with OTP
            |
user enters the OTP in application
            |
Django chceks whether it is correct and whether it has expired
            |
if everything is correct, rmail gets verified 

3. Complete signup and OTP verification flow
Signup with email OTP
1. User submits signup form
   
   Name, email and password.
2. Django validates the data
   
   Checks whether the email is already registered.
3. Create an inactive account
   
   Save the user with is_active=False.
4. Generate OTP
   
   Generate a random six-digit OTP.
5. Store OTP securely
   
   Store a hashed OTP and expiry time in the database or another suitable store.
6. Send OTP through email
   
   Django sends the OTP to the user's email.
7. User submits OTP
   
   User enters the received OTP.
8. Verify OTP
   
   Check correctness, expiry and attempt limits.
9. Activate account
   
   Set is_active=True and mark email as verified.

6. What is OTP expiry?
OTP should not remain valid forever
OTP generated: 10:00 AM
OTP expiry: 10:05 AM

if timezone.now() > otp.expires_at:
    return Response({
        "message": "OTP has expired"
    })

We should also implement:
- Maximum verification attempts, for example 5.
- OTP expiry, for example 5 minutes.
- Resend OTP cooldown, for example 60 seconds.
- OTP invalidation after successful verification.
- Rate limiting to prevent automated guessing.

8. How do we generate OTP in Python?
Python provides the secrets module for generating secure random values.
import secrets

otp = str(secrets.randbelow(900000) + 100000)

print(otp)

here randbelow(900000) generates random no from 0 to 900000 excluding
and + 100000 ensures the otp is 6 digits

Why use secrets instead of random?
- secrets is designed for security-sensitive random values.
- random is designed for general-purpose randomness and is not appropriate for security tokens.

2. What is SMTP?
stands for Simple mail transfer protocol
SMTP is a communication protocol used  to send emails from one system to another

The process:
1. User registers in your application.
2. Django prepares the email.
3. Django connects to an SMTP server.
4. SMTP server accepts the email.
5. Email is delivered to the recipient's mailbox.

3. What is EMAIL_BACKEND in Django?
Django provides different email backends.

An email backend tells Django how to send an email.

For example, should Django:
- Send email through Gmail?
- Send email through Mailtrap?
- Print the email content in the terminal?
- Use another SMTP server?