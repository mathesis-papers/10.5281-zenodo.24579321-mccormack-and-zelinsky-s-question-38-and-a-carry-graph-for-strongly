import Target

theorem wishpool_solution : wishpool_target_prop := by
  unfold wishpool_target_prop complementaryDivisorWitness
  -- Each existential ranges over the powerset of a finite divisor set.
  constructor <;> decide +kernel
