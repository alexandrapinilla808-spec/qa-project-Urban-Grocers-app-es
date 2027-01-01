
import data
import sender_stand_request


def get_new_user_token():
    response = sender_stand_request.post_new_user(data.user_body)
    assert response.status_code == 201
    return response.json()["authToken"]


def get_kit_body(name):
    current_body = data.kit_body.copy()
    current_body["name"] = name
    return current_body


def positive_assert(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert(kit_body):
    auth_token = get_new_user_token()
    response = sender_stand_request.post_new_client_kit(
        kit_body, auth_token
    )
    assert response.status_code == 400


def test_create_kit_1_letter_in_name_get_success_response():
    positive_assert(get_kit_body("a"))


def test_create_kit_511_letters_in_name_get_success_response():
    positive_assert(get_kit_body(data.name_511))


def test_create_kit_0_letters_in_name_get_error_response():
    negative_assert(get_kit_body(""))


def test_create_kit_512_letters_in_name_get_error_response():
    negative_assert(get_kit_body(data.name_512))


def test_create_kit_special_characters_in_name_get_success_response():
    positive_assert(get_kit_body('"№%@",'))


def test_create_kit_spaces_in_name_get_success_response():
    positive_assert(get_kit_body(" A Aaa "))


def test_create_kit_numbers_in_name_get_success_response():
    positive_assert(get_kit_body("123"))


def test_create_kit_no_name_get_error_response():
    current_body = data.kit_body.copy()
    current_body.pop("name")
    negative_assert(current_body)


def test_create_kit_number_type_name_get_error_response():
    negative_assert(get_kit_body(123))
