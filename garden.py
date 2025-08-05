import spacy

# Load  spaCy model
nlp = spacy.load("en_core_web_sm")

# gardenpathsentence defenition
gardenpathSentences = [
    "The old man the boats.",
    "The present king of France is bald"
    "The man whistling tunes pianos.",
    "Mary gave the child a Band-Aid.",
    "That Jill is never here hurts.",
    "The cotton clothing is made of grows in Mississippi."
]

#  sentence process, tokenize, and perform named entity recognition
for sentence in gardenpathSentences:
    doc = nlp(sentence)
    print("Original Sentence:", sentence)
    for token in doc:
        entity = token.ent_type_
        entity_explanation = spacy.explain(entity)
        print(f"Token: {token.text}\tEntity: {entity}\tNER Explanation: {entity_explanation}")

'''entity lookup explanation
firstly PERSON standing for names of people:
In the sentence 'Mary gave the child a Band-Aid' our intuiton appears
correct due to the association between  enitity merson and Mary
as Mary is a name given to a person.



secondly, GPE standing for countries and other geo-political entities
in the sentence "The cotton clothing is made of grows in Mississippi.", the entity "GPE" is associated with "Mississippi,"
the entity (GPE) is associated with 'Missisipi' and seems somewhat out of place. This may be because I associated it with the river
however upon reflection it became clearer when considering Missisipi as
a geo-political entity, the state of missisipi.

'''
