from rest_framework import serializers

class BudgetSerializer(serializers.Serializer):
    income = serializers.FloatField()
    expenses = serializers.ListField(
        child=serializers.FloatField(),
        allow_empty=False
    )

    def validate_income(self, value):
        if value <= 0:
            raise serializers.ValidationError("Income must be positive.")
        return value
