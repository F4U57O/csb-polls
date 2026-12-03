# FLAW 2: Cryptographic failures (fixed)

Exact source link pinpointing flaw 2:
https://github.com/F4U57O/csb-polls/blob/4acec2293f56f443dfdfa9224482fe3b49f7ed12/polls/views.py#L53-L64
https://github.com/F4U57O/csb-polls/blob/4acec2293f56f443dfdfa9224482fe3b49f7ed12/polls/models.py#L29-L48

When adding a new question, you must enter a required secret token. Remember it. Voting requires a valid token.

In the flawed version (FLAW):

- The token is stored in plain text in the database and checked with a direct string comparison.

- Anyone with database/admin access can read the plain-text token, and if a question was previously hashed in FIX mode and you switch back to FLAW mode, even pasting the stored hash string passes the direct equality check.

In the fixed version (FIX):

- The token is hashed before saving and verified using check_password().

- If a question was created without hashing (in FLAW mode), voting is blocked in FIX mode even if you enter the right token.

Instructions for testing the fix:

Models.py and view.py:

Uncomment every line that has # Cryptographic Failure FIX

Comment every line that has # Cryptographic Failure FLAW
