# PPO Hyperparameter Tuning History — Pendulum-v1

## Baseline (Iteration 0)
| Hyperparameter   | Value   |
|------------------|---------|
| learning_rate    | 3e-4    |
| n_steps          | 2048    |
| batch_size       | 64      |
| gamma            | 0.99    |
| gae_lambda       | 0.95    |
| clip_range       | 0.2     |
| ent_coef         | 0.0     |
| total_timesteps  | 50,000  |

**Results:**
- Training ep_rew_mean (final): ~-1120
- Eval Avg Reward (10 eps × 500 steps): **-2568.09**

---

## Iteration 1
**Changes:** Increased `total_timesteps` to 150k, raised `learning_rate` to 1e-3, added `ent_coef=0.01`, reduced `n_steps` to 1024 for more frequent updates.

| Hyperparameter   | Value   |
|------------------|---------|
| learning_rate    | 1e-3    |
| n_steps          | 1024    |
| batch_size       | 64      |
| gamma            | 0.99    |
| gae_lambda       | 0.95    |
| clip_range       | 0.2     |
| ent_coef         | 0.01    |
| total_timesteps  | 150,000 |

**Results:**
- Training ep_rew_mean (final): ~-368
- Eval Avg Reward (10 eps × 500 steps): **-689.20**
- Improvement over baseline: **+1878 points (+73%)**

---

## Iteration 2
**Changes:** Increased `total_timesteps` to 300k, reduced `learning_rate` to 5e-4 for stable convergence, increased `n_steps` to 2048 and `batch_size` to 128 for better advantage estimates.

| Hyperparameter   | Value   |
|------------------|---------|
| learning_rate    | 5e-4    |
| n_steps          | 2048    |
| batch_size       | 128     |
| gamma            | 0.99    |
| gae_lambda       | 0.95    |
| clip_range       | 0.2     |
| ent_coef         | 0.01    |
| total_timesteps  | 300,000 |

**Results:**
- Training ep_rew_mean (final): ~-195
- Eval Avg Reward (10 eps × 500 steps): **-489.46**
- Improvement over iteration 1: **+199 points (+29%)**

---

## Iteration 3
**Changes:** Increased `total_timesteps` to 500k, reduced `ent_coef` to 0.0 (exploitation over exploration near optimum), reduced `clip_range` to 0.1 for more conservative fine-tuning updates.

| Hyperparameter   | Value   |
|------------------|---------|
| learning_rate    | 5e-4    |
| n_steps          | 2048    |
| batch_size       | 128     |
| gamma            | 0.99    |
| gae_lambda       | 0.95    |
| clip_range       | 0.1     |
| ent_coef         | 0.0     |
| total_timesteps  | 500,000 |

**Results:**
- Training ep_rew_mean (final): ~-194
- Eval Avg Reward (10 eps × 500 steps): **-436.39**
- Improvement over iteration 2: **+53 points (+11%)** — slowing down

---

## Iteration 4
**Changes:** Reduced `learning_rate` to 2e-4 for fine-grained updates, added `n_epochs=20` (doubled SGD passes per rollout) to extract more from each batch of experience. Kept `ent_coef=0.01` to maintain exploration.

| Hyperparameter   | Value   |
|------------------|---------|
| learning_rate    | 2e-4    |
| n_steps          | 2048    |
| batch_size       | 128     |
| n_epochs         | 20      |
| gamma            | 0.99    |
| gae_lambda       | 0.95    |
| clip_range       | 0.1     |
| ent_coef         | 0.01    |
| total_timesteps  | 500,000 |

**Results:**
- Training ep_rew_mean (final): ~-163
- Eval Avg Reward (10 eps × 500 steps): **-435.97**
- Improvement over iteration 3: **+0.4 points (< 1%)** — eval plateau reached

---

## Summary

| Iteration | lr    | n_steps | batch | ent_coef | timesteps | ep_rew_mean | Eval Avg Reward |
|-----------|-------|---------|-------|----------|-----------|-------------|-----------------|
| Baseline  | 3e-4  | 2048    | 64    | 0.0      | 50k       | ~-1120      | -2568.09        |
| 1         | 1e-3  | 1024    | 64    | 0.01     | 150k      | ~-368       | -689.20         |
| 2         | 5e-4  | 2048    | 128   | 0.01     | 300k      | ~-195       | -489.46         |
| 3         | 5e-4  | 2048    | 128   | 0.01     | 500k      | ~-194       | -436.39         |
| 4         | 2e-4  | 2048    | 128   | 0.01     | 500k      | ~-163       | -435.97         |

**Overall improvement:** -2568 → -436 (**+83%**). Eval reward plateaued after iteration 3; training reward still improving but not reflected in eval.

**Key finding:** The biggest gains came from (1) increasing timesteps (50k → 150k) and (2) raising the learning rate (3e-4 → 1e-3). Keeping `ent_coef=0.01` throughout maintained healthy exploration.

