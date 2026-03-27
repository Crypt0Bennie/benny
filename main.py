#!/usr/bin/env python3
import typer
from rich.console import Console
from rich.table import Table
from rich.prompt import Prompt, Confirm
import time

from config import w3, account, console

app = typer.Typer(help="Web3.py CLI Bot - Interact with Ethereum & DEXes")

@app.command()
def balance(address: str = None):
    """Check ETH balance of an address"""
    if not address:
        if not account:
            address = Prompt.ask("Enter address to check")
        else:
            address = account.address

    balance_wei = w3.eth.get_balance(address)
    balance_eth = w3.from_wei(balance_wei, 'ether')
    
    console.print(f"[bold]Balance of {address}:[/bold] [cyan]{balance_eth:.6f} ETH[/cyan]")

@app.command()
def info():
    """Show blockchain info"""
    console.print(f"[bold]Connected to chain ID:[/bold] {w3.eth.chain_id}")
    console.print(f"[bold]Latest block:[/bold] {w3.eth.block_number}")

@app.command()
def send(to: str, amount: float):
    """Send ETH (use with caution!)"""
    if not account:
        console.print("[red]No private key loaded. Add PRIVATE_KEY to .env[/red]")
        return

    if not Confirm.ask(f"Send {amount} ETH to {to}?"):
        return

    tx = {
        'to': to,
        'value': w3.to_wei(amount, 'ether'),
        'gas': 21000,
        'gasPrice': w3.eth.gas_price,
        'nonce': w3.eth.get_transaction_count(account.address),
        'chainId': w3.eth.chain_id
    }

    signed_tx = w3.eth.account.sign_transaction(tx, account.key)
    tx_hash = w3.eth.send_raw_transaction(signed_tx.raw_transaction)
    
    console.print(f"[green]Transaction sent![/green] Hash: {tx_hash.hex()}")
    console.print("Waiting for receipt...")
    receipt = w3.eth.wait_for_transaction_receipt(tx_hash)
    console.print(f"[green]Confirmed in block {receipt.blockNumber}[/green]")

# Add more commands: swap, monitor, etc.

if __name__ == "__main__":
    app()

@app.command()
def menu():
    """Interactive menu"""
    while True:
        console.clear()
        console.print("[bold magenta]=== Web3 CLI Bot ===[/bold magenta]")
        
        choice = Prompt.ask(
            "Choose action",
            choices=["balance", "info", "send", "exit"],
            default="balance"
        )
        
        if choice == "exit":
            break
        elif choice == "balance":
            balance()
        elif choice == "info":
            info()
        elif choice == "send":
            to = Prompt.ask("Recipient address")
            amount = float(Prompt.ask("Amount in ETH"))
            send(to, amount)
        
        console.print("\nPress Enter to continue...")
        input()
