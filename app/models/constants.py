GET_READY_MIN = 5
GET_READY_MAX = 20

WORKOUT_MIN = 1
WORKOUT_MAX = 3600

REST_MIN = 0
REST_MAX = 600

RECOVERY_MIN = 0
RECOVERY_MAX = 900

REPETITIONS_MIN = 1
REPETITIONS_MAX = 999

# Readability aliases for callers that think in terms of maximums. They point
# at the same values as the ranges above so there is a single source of truth.
MAX_WORKOUT_DURATION = WORKOUT_MAX      # 1 hora
MAX_REST_DURATION = REST_MAX            # 10 minutos
MAX_RECOVERY_DURATION = RECOVERY_MAX    # 15 minutos
