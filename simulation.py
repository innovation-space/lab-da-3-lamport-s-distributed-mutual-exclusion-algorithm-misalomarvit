
import simpy
from lamport import Process

def process_run(env, process, processes):
    yield env.timeout(1)

    req = process.send_request()

    # Broadcast request
    for p in processes:
        if p.pid != process.pid:
            p.receive_request(req[0])
            process.receive_reply()

    # WAIT phase
    while not process.can_enter_cs():
        yield env.timeout(1)

    print(f"P{process.pid} ENTER CS at {env.now}")

    yield env.timeout(2)

    print(f"P{process.pid} EXIT CS")

def run_simulation(n):
    env = simpy.Environment()
    processes = [Process(i, env, n) for i in range(n)]

    for p in processes:
        env.process(process_run(env, p, processes))

    env.run(until=20)