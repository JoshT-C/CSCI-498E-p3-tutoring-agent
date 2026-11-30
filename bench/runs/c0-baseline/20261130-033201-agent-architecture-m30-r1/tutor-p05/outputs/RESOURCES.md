# Agent architecture Resources

## Knowledge

- [Paper: "Proximal Policy Optimization Algorithms" by Schulman, Wolski, Dhariwal, Radford & Klimov (2017)](https://arxiv.org/abs/1707.06347)
  The original PPO paper: the clipped surrogate objective, and why PPO allows multiple epochs of minibatch updates per batch of rollouts. Use for: the PPO objective itself and the "stay near the old policy" idea.
- [Paper: "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning" (2025)](https://arxiv.org/abs/2501.12948)
  A frontier model trained with large-scale pure RL on verifiable rewards. Use for: what "the best models are trained with RL" actually means at the labs.
- [Paper: "ToolRL: Reward is All Tool Learning Needs" (2025)](https://arxiv.org/abs/2504.13958)
  RL reward design for LLM tool calling, trained with GRPO (a PPO variant); reports gains over both base and SFT models. Use for: how tool-use rewards are designed and what RL buys over SFT for tool calling.
