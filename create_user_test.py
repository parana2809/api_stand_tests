import sender_stand_request
import data

def get_user_body(first_name): # esta función cambia los valores en el parámetro "firstName"
    current_body = data.user_body.copy() # el diccionario que contiene el cuerpo de solicitud se copia del archivo "data" (datos) para conservar los datos del diccionario de origen
    current_body["firstName"] = first_name # Se cambia el valor del parámetro firstName
    return current_body # Se devuelve un nuevo diccionario con el valor firstName requerido

def positive_assert(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    assert user_response.status_code == 201
    assert user_response.json()["authToken"] != ""

    users_table_response = sender_stand_request.get_users_table()
    str_user = user_body["firstName"] + "," + user_body["phone"] + "," \
              + user_body["address"] + ",,," + user_response.json()["authToken"]

    assert users_table_response.text.count(str_user) == 1

def negative_assert_symbol(first_name):
    user_body = get_user_body(first_name)
    user_response = sender_stand_request.post_new_user(user_body)
    message_response = "Has introducido un nombre de usuario no válido. El nombre solo puede '\
                       'contener letras del alfabeto latino, la longitud debe ser de 2 a 15 ' \
                       'caracteres.'"

    assert user_response.status_code == 400
    assert user_response.json()["code"] == 400
    assert user_response.json()["message"] != message_response

def negative_assert_no_firstname(user_body):
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
    assert response.json()["code"] == 400
    assert response.json()["message"] == "No se han aprobado todos los parámetros requeridos"

# Prueba 1. Usuario o usuaria creada con éxito. El parámetro firstName contiene 2 caracteres
def test_create_user_2_letter_in_first_name_get_success_response():
    positive_assert("Aa")

# Prueba 2. Usuario o usuaria creada con éxito. El parámetro firstName contiene 15 caracteres
def test_create_user_15_letter_in_first_name_get_success_response():
        positive_assert("Aaaaaaaaaaaaaaa")

# Prueba 3. Error. El parámetro firstName contiene 1 carácter
def test_create_user_1_letter_in_first_name_get_success_response():
    negative_assert_symbol("A")

# Prueba 4. Error. El parámetro firstName contiene 16 caracteres
def test_create_user_16_letter_in_first_name_get_success_response():
    negative_assert_symbol("Аааааааааааааааа")

# Prueba 5. Usuario o usuaria creada con éxito. El parámetro firstName contiene caracteres latinos / Error
def test_create_user_space_letter_in_first_name_get_success_response():
    negative_assert_symbol("A Aaa")

# Prueba 6. Error. El parámetro firstName contiene un string de caracteres especiales
def test_create_user_special_symbols_in_first_name_get_success_response():
    negative_assert_symbol("№%@")

# Prueba 7. Error. El parámetro firstName contiene un string de dígitos
def test_create_user_no_numbers_allowed_in_first_name_get_success_response():
    negative_assert_symbol("123")

# Prueba 8. Error. Falta el parámetro firstName en la solicitud
def test_create_user_no_first_name_get_error_response():
    user_body = data.user_body.copy()
    user_body.pop("firstName")
    negative_assert_no_firstname(user_body)

# Prueba 9. Error. El parámetro contiene un string vacío
def test_create_user_empty_first_name_get_error_response():
    user_body = get_user_body("")
    negative_assert_no_firstname(user_body)

# Prueba 10. Error. El tipo del parámetro firstName: número 12
def test_create_user_number_type_first_name_get_error_response():
    user_body = get_user_body(12)
    response = sender_stand_request.post_new_user(user_body)
    assert response.status_code == 400
