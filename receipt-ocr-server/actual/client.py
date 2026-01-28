"""Actual Budget API client integration."""
from datetime import datetime, timedelta
from typing import List, Dict, Any, Optional
import httpx


class ActualBudgetClient:
    """Client for interacting with Actual Budget API."""

    def __init__(self, server_url: str, password: str, budget_id: str):
        """
        Initialize Actual Budget client.

        Args:
            server_url: Base URL of Actual Budget server
            password: Server password
            budget_id: Budget sync ID
        """
        self.server_url = server_url.rstrip('/')
        self.password = password
        self.budget_id = budget_id
        self.session_token: Optional[str] = None

    async def authenticate(self) -> bool:
        """
        Authenticate with Actual Budget server.

        Returns:
            True if authentication successful
        """
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.server_url}/account/login",
                    json={"password": self.password}
                )
                response.raise_for_status()

                data = response.json()
                self.session_token = data.get('token')
                return self.session_token is not None

        except Exception as e:
            print(f"Authentication error: {e}")
            return False

    async def create_transaction(
        self,
        account_id: str,
        receipt_data: Dict[str, Any]
    ) -> Optional[str]:
        """
        Create a new transaction from receipt data.

        Args:
            account_id: Account ID to create transaction in
            receipt_data: Receipt data containing merchant, date, total, etc.

        Returns:
            Transaction ID if successful, None otherwise
        """
        try:
            # Ensure authenticated
            if not self.session_token:
                await self.authenticate()

            # Parse date
            date = receipt_data.get('date')
            if isinstance(date, str):
                date = datetime.fromisoformat(date.replace('Z', '+00:00'))

            # Format transaction data
            transaction = {
                "account": account_id,
                "date": date.strftime("%Y-%m-%d"),
                "payee_name": receipt_data.get('merchant', 'Unknown'),
                "notes": f"Receipt: {receipt_data.get('file_name', 'receipt.jpg')}",
                "amount": int(-abs(receipt_data.get('total', 0)) * 100),  # Expenses are negative, in cents
                "imported_id": f"receipt-{receipt_data.get('id', '')}"
            }

            # Add item details to notes if available
            items = receipt_data.get('items', [])
            if items:
                item_lines = [f"- {item['name']}: ${item['price']:.2f}" for item in items[:10]]
                transaction['notes'] += "\n\nItems:\n" + "\n".join(item_lines)

            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{self.server_url}/api/v1/{self.budget_id}/transactions",
                    headers={"Authorization": f"Bearer {self.session_token}"},
                    json=transaction
                )
                response.raise_for_status()

                result = response.json()
                return result.get('data', {}).get('id')

        except Exception as e:
            print(f"Transaction creation error: {e}")
            return None

    async def find_matching_transactions(
        self,
        account_id: str,
        receipt_date: datetime,
        amount: float,
        window_days: int = 2
    ) -> List[Dict[str, Any]]:
        """
        Find transactions matching receipt criteria.

        Args:
            account_id: Account ID to search in
            receipt_date: Receipt date
            amount: Receipt total amount
            window_days: Days before/after receipt date to search

        Returns:
            List of matching transactions
        """
        try:
            # Ensure authenticated
            if not self.session_token:
                await self.authenticate()

            # Calculate date range
            start_date = receipt_date - timedelta(days=window_days)
            end_date = receipt_date + timedelta(days=window_days)

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.server_url}/api/v1/{self.budget_id}/transactions",
                    headers={"Authorization": f"Bearer {self.session_token}"},
                    params={
                        "account": account_id,
                        "start_date": start_date.strftime("%Y-%m-%d"),
                        "end_date": end_date.strftime("%Y-%m-%d")
                    }
                )
                response.raise_for_status()

                transactions = response.json().get('data', [])

                # Filter by amount (within 1% variance)
                amount_cents = abs(amount) * 100
                matching = []

                for txn in transactions:
                    txn_amount = abs(txn.get('amount', 0))
                    amount_diff = abs(txn_amount - amount_cents)

                    if amount_diff < (amount_cents * 0.01):
                        # Convert amount back to dollars for consistency
                        txn['amount'] = txn_amount / 100.0
                        matching.append(txn)

                return matching

        except Exception as e:
            print(f"Transaction search error: {e}")
            return []

    async def update_transaction(
        self,
        transaction_id: str,
        receipt_data: Dict[str, Any]
    ) -> bool:
        """
        Update existing transaction with receipt data.

        Args:
            transaction_id: Transaction ID to update
            receipt_data: Receipt data to add to transaction

        Returns:
            True if update successful
        """
        try:
            # Ensure authenticated
            if not self.session_token:
                await self.authenticate()

            # Get existing transaction
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.server_url}/api/v1/{self.budget_id}/transactions/{transaction_id}",
                    headers={"Authorization": f"Bearer {self.session_token}"}
                )
                response.raise_for_status()

                transaction = response.json().get('data', {})

                # Update with receipt data
                existing_notes = transaction.get('notes', '')
                receipt_note = f"\n\nReceipt: {receipt_data.get('file_name', 'receipt.jpg')}"

                # Add item details
                items = receipt_data.get('items', [])
                if items:
                    item_lines = [f"- {item['name']}: ${item['price']:.2f}" for item in items[:10]]
                    receipt_note += "\n\nItems:\n" + "\n".join(item_lines)

                transaction['notes'] = existing_notes + receipt_note
                transaction['imported_id'] = f"receipt-{receipt_data.get('id', '')}"

                # Update transaction
                response = await client.put(
                    f"{self.server_url}/api/v1/{self.budget_id}/transactions/{transaction_id}",
                    headers={"Authorization": f"Bearer {self.session_token}"},
                    json=transaction
                )
                response.raise_for_status()

                return True

        except Exception as e:
            print(f"Transaction update error: {e}")
            return False

    async def get_accounts(self) -> List[Dict[str, Any]]:
        """
        Get list of accounts in budget.

        Returns:
            List of account dictionaries
        """
        try:
            # Ensure authenticated
            if not self.session_token:
                await self.authenticate()

            async with httpx.AsyncClient() as client:
                response = await client.get(
                    f"{self.server_url}/api/v1/{self.budget_id}/accounts",
                    headers={"Authorization": f"Bearer {self.session_token}"}
                )
                response.raise_for_status()

                return response.json().get('data', [])

        except Exception as e:
            print(f"Error fetching accounts: {e}")
            return []
