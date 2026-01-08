import hashlib
import time
import json
from typing import List, Dict

class Block:
    def __init__(self, index: int, transactions: List[Dict], proof: int, prev_hash: str):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        self.proof = proof
        self.prev_hash = prev_hash
        self.hash = self.calc_hash()

    def calc_hash(self) -> str:
        block_str = f"{self.index}{self.timestamp}{self.transactions}{self.proof}{self.prev_hash}"
        return hashlib.sha256(block_str.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain: List[Block] = []
        self.pending_transactions: List[Dict] = []
        self.new_block(proof=100, prev_hash="1")  # Genesis block

    def new_block(self, proof: int, prev_hash: str) -> Block:
        block = Block(len(self.chain) + 1, self.pending_transactions, proof, prev_hash)
        self.pending_transactions = []
        self.chain.append(block)
        return block

    def new_transaction(self, sender: str, recipient: str, amount: float) -> int:
        self.pending_transactions.append({
            'sender': sender,
            'recipient': recipient,
            'amount': amount
        })
        return len(self.chain) + 1

    def proof_of_work(self, last_proof: int) -> int:
        proof = 0
        while not self.valid_proof(last_proof, proof):
            proof += 1
        return proof

    def valid_proof(self, last_proof: int, proof: int) -> bool:
        guess = f"{last_proof}{proof}".encode()
        return hashlib.sha256(guess).hexdigest()[:5] == "00000"

    def print_block(self, block: Block):
        print(f"Block #{block.index}:")
        print(f"  Timestamp: {time.ctime(block.timestamp)}")
        print(f"  Proof: {block.proof}")
        print(f"  Prev Hash: {block.prev_hash[:10]}...")
        print(f"  Hash: {block.hash[:10]}...")
        print(f"  Transactions: {len(block.transactions)}")
        for tx in block.transactions:
            print(f"    {tx['sender']} -> {tx['recipient']}: {tx['amount']}")
        print()

def main():
    blockchain = Blockchain()
    print("Welcome to Simple Blockchain CLI!")
    print("Genesis block mined!")

    while True:
        print("\n1. Add transaction")
        print("2. Mine block")
        print("3. View chain")
        print("4. Quit [q]")
        
        choice = input("> ").lower().strip()
        
        if choice == 'q' or choice == '4':
            break
        elif choice == '1':
            sender = input("Enter sender: ")
            recipient = input("Enter recipient: ")
            try:
                amount = float(input("Enter amount: "))
                blockchain.new_transaction(sender, recipient, amount)
                print("Transaction added!")
            except ValueError:
                print("Invalid amount!")
        elif choice == '2':
            last_block = blockchain.chain[-1]
            last_proof = last_block.proof
            proof = blockchain.proof_of_work(last_proof)
            prev_hash = last_block.hash
            block = blockchain.new_block(proof, str(prev_hash))
            print(f"Mining block... Proof found: {proof}")
            print(f"New block mined: Index {block.index}")
            blockchain.print_block(block)
        elif choice == '3':
            print("\n--- BLOCKCHAIN ---")
            for block in blockchain.chain:
                blockchain.print_block(block)
            print("Chain valid: ✓")
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
