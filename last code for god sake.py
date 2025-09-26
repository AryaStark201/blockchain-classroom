Python 3.13.5 (v3.13.5:6cb20a219a8, Jun 11 2025, 12:23:45) [Clang 16.0.0 (clang-1600.0.26.6)] on darwin
Enter "help" below or click "Help" above for more information.
# classroom_crypto.py
import streamlit as st
import hashlib
import time
from collections import defaultdict

# ---------------- Blockchain Class ----------------
class Block:
    def _init_(self, index, timestamp, student, coins, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.student = student
        self.coins = coins
        self.previous_hash = previous_hash
        self.hash = self.compute_hash()

    def compute_hash(self):
        block_string = f"{self.index}{self.timestamp}{self.student}{self.coins}{self.previous_hash}"
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def _init_(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0, time.time(), "Genesis", 0, "0")
        self.chain.append(genesis_block)

    def add_block(self, student, coins):
        previous_block = self.chain[-1]
        new_block = Block(len(self.chain), time.time(), student, coins, previous_block.hash)
        self.chain.append(new_block)

    def get_balances(self):
        balances = defaultdict(int)
        for block in self.chain:
            if block.student != "Genesis":
                balances[block.student] += block.coins
        return balances

# ---------------- Streamlit App ----------------
st.set_page_config(page_title="Classroom Crypto", layout="wide")
st.title("📚 Classroom Cryptocurrency System")

# Initialize blockchain in session state
if "blockchain" not in st.session_state:
    st.session_state.blockchain = Blockchain()

blockchain = st.session_state.blockchain

# Tabs for features
tab1, tab2, tab3, tab4 = st.tabs(["Mine Coin 🏆", "Transfer Coins 🔄", "Check Balances 💰", "Leaderboard 📊"])

# ---------- Mine Coin ----------
with tab1:
    st.header("Teacher Rewards Students")
    student_name = st.text_input("Enter Student Name:")
    if st.button("Give 1 Coin"):
        if student_name:
            blockchain.add_block(student_name, 1)
            st.success(f"✅ 1 Coin awarded to {student_name}!")
        else:
...             st.warning("Please enter a student name.")
... 
... # ---------- Transfer Coins ----------
... with tab2:
...     st.header("Transfer Coins Between Students")
...     balances = blockchain.get_balances()
...     students = list(balances.keys())
...     
...     if len(students) >= 2:
...         sender = st.selectbox("Sender", students)
...         receiver = st.selectbox("Receiver", [s for s in students if s != sender])
...         amount = st.number_input("Amount to Transfer", min_value=1, max_value=balances[sender], step=1)
... 
...         if st.button("Transfer Coins"):
...             if amount <= balances[sender]:
...                 blockchain.add_block(sender, -amount)
...                 blockchain.add_block(receiver, amount)
...                 st.success(f"✅ Transferred {amount} coins from {sender} to {receiver}!")
...             else:
...                 st.error("❌ Sender does not have enough coins.")
...     else:
...         st.info("At least 2 students needed to transfer coins.")
... 
... # ---------- Check Balances ----------
... with tab3:
...     st.header("Student Balances")
...     balances = blockchain.get_balances()
...     for student, coins in balances.items():
...         st.write(f"{student}: {coins} Coins")
... 
... # ---------- Leaderboard ----------
... with tab4:
...     st.header("Leaderboard")
...     balances = blockchain.get_balances()
...     sorted_balances = sorted(balances.items(), key=lambda x: x[1], reverse=True)
...     for rank, (student, coins) in enumerate(sorted_balances, start=1):
