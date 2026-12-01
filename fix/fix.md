# FLAW 2: Cryptographic failures (fixed)

Exact source link pinpointing flaw 2:
https://github.com/F4U57O/csb-polls/blob/11051184b8d0fec17653345c842f8b900d38df26/polls/views.py#L53-L65
https://github.com/F4U57O/csb-polls/blob/11051184b8d0fec17653345c842f8b900d38df26/polls/models.py#L29-L55

Now the app uses random.choices() to generate the weak version of the secret tokens, and you no longer input them manually in the form instead, tokens are automatically generated in both the flawed and fixed versions.

The secret tokens now stay unchanged even when a question is updated. (As shown in flaw-2-after-1, after-3, and after-4.png, the token does not change.)

Flaw-2-after-2.png shows voting with a properly hashed token. For demonstration purposes, if a question was created while flawed (unhashed token), voting is blocked in the fixed version so the app checks whether the token is already hashed.

The flawed version allows voting on polls with its weak token check, where the fixed version enforces hashed tokens (secrets + make_password / check_password) and blocks unhashed tokens.

Instructions for testing the fix:

Models.py and view.py:

Uncomment every line that has # Cryptographic Failure FIX

Comment every line that has # Cryptographic Failure FLAW
