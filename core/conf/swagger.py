SWAGGER_SETTINGS = {
    'SECURITY_DEFINITIONS': {
        'basic': {
            'type': 'basic'
        },
        'Bearer': {
            'type': 'apiKey',
            'name': 'Authorization',
            'in': 'header',
            'description': 'Type in the *\'Value\'* input box below: **\'Bearer &lt;JWT&gt;\'**,'
                           ' where JWT is the JSON web token you get back when logging in.'
        },
        'Token': {
            'type': 'apiKey',               # apiKey turi — header orqali token yuboriladi
            'name': 'token',               # Header nomi
            'in': 'header',                # Header orqali yuboriladi
            'description': 'Enter your token in the format: **token: your_token_here**'
        }
    },
    'SECURITY': [{'Token': []}],
    'DOC_EXPANSION': 'none',

}
