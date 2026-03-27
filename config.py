import os
from web3 import Web3
from dotenv import load_dotenv
from rich.console import Console

load_dotenv()
console = Console()

RPC_URL = os.getenv("rpcUrl")
PRIVATE_KEY = os.getenv("PRIVATE_KEY")

if not RPC_URL:
    console.print("[red]Error: RPC_URL not found in .env[/red]")
    exit(1)

w3 = Web3(Web3.HTTPProvider(RPC_URL))

if not w3.is_connected():
    console.print("[red]Failed to connect to RPC[/red]")
    exit(1)

account = 0x0B9BC785fd2Bea7bf9CB81065cfAbA2fC5d0286B
console.print(f"[green]Loaded wallet:[/green] {account}")
#if PRIVATE_KEY:
  #  from eth_account import Account
   # account = Account.from_key(PRIVATE_KEY)
   # console.print(f"[green]Loaded wallet:[/green] {account.address}")
