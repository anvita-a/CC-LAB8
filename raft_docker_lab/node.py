import asyncio
import sys
import raftos

async def main():
    node_id = int(sys.argv[1])
    
    nodes = {
        1: '172.28.0.2:8001',
        2: '172.28.0.3:8002',
        3: '172.28.0.4:8003',
        4: '172.28.0.5:8004',
        5: '172.28.0.6:8005',
    }
    
    host, port = nodes[node_id].split(':')
    port = int(port)
    peers = [addr for nid, addr in nodes.items() if nid != node_id]
    
    print(f"Starting Node {node_id} at {nodes[node_id]}", flush=True)
    
    raftos.configure({
        'logs_path': f'/tmp/node{node_id}',
    })
    
    await raftos.register(
        f'{host}:{port}',
        cluster=peers
    )
    
    while True:
        leader = raftos.get_leader()
        if leader is None:
            print(f"[Node {node_id}] No leader elected yet", flush=True)
        elif leader == f'{host}:{port}':
            print(f"[LEADER Node {node_id}] I am the leader", flush=True)
        else:
            print(f"[FOLLOWER Node {node_id}] Current leader: {leader}", flush=True)
        await asyncio.sleep(1)

if __name__ == '__main__':
    asyncio.run(main())