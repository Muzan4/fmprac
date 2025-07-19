class RecurrenceRelation:
    def __init__(self, relation, initial_conditions):
        self.relation = relation
        self.initial_conditions = initial_conditions

class SequenceTerm:
    def __init__(self, index, value):
        self.index = index
        self.value = value

class RecurrenceResult:
    def __init__(self, terms):
        self.terms = terms

    def get_values(self):
        return [term.value for term in self.terms]

    def get_indices(self):
        return [term.index for term in self.terms]