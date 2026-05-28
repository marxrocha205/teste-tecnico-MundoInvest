# Arquivo responsável por armazenar as strings literais das mutations GraphQL
#  exigidas pelo Pipefy.

CREATE_CARD_MUTATION = """
mutation createCard($pipe_id: ID!, $fields_attributes: [FieldValueInput]) {
  createCard(
    input: {
      pipe_id: $pipe_id
      fields_attributes: $fields_attributes
    }
  ) {
    card {
      id
      title
    }
  }
}
"""

UPDATE_CARD_FIELD_MUTATION = """
mutation updateCardField($card_id: ID!, $field_id: ID!, $new_value: [String]) {
  updateCardField(
    input: {
      card_id: $card_id
      field_id: $field_id
      new_value: $new_value
    }
  ) {
    card {
      id
    }
  }
}
"""