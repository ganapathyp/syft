import torch
import torch.nn as nn
import torch.optim as optim
from model import Net

def train_dp(model_state, data, lr=0.1, clip=1.0, noise=0.3):
    model = Net()
    model.load_state_dict(model_state)
    X, y = data['x'], data['y']
    opt = optim.SGD(model.parameters(), lr=lr)
    loss_fn = nn.MSELoss()

    opt.zero_grad()
    pred = model(X)
    loss = loss_fn(pred, y)
    loss.backward()

    nn.utils.clip_grad_norm_(model.parameters(), clip)
    with torch.no_grad():
        for p in model.parameters(): p.grad += noise * torch.randn_like(p.grad)

    opt.step()
    return model.state_dict()
