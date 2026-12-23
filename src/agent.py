from pathlib import Path
import sys
import json

import pandas as pd
import joblib

ROOT = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(ROOT / "src"))

from policy_retrieval import PolicyRetriever, answer_policy_question


class SwiggyCareAgent:

    def __init__(self):
        self.memory = []

        self.ticket_model = joblib.load(
            ROOT / "model" / "ticket_classifier.joblib"
        )

        self.refund_model = joblib.load(
            ROOT / "model" / "refund_model.joblib"
        )

        self.policy_retriever = PolicyRetriever()

        self.orders = pd.read_csv(
            ROOT / "data" / "processed" / "orders_clean.csv"
        )

    def classify_ticket(self, text):
        category = self.ticket_model.predict([text])[0]

        return {
            "tool": "ticket_classifier",
            "category": str(category)
        }

    def predict_refund(self, order_id):

        matching = self.orders[
            self.orders["order_id"].astype(str)
            == str(order_id)
        ]

        if matching.empty:
            return {
                "tool": "refund_predictor",
                "error": "Order not found"
            }

        excluded = [
            "refund_requested",
            "order_id",
            "customer_id",
            "order_date",
            "actual_delivery_min"
        ]

        X = matching.drop(
            columns=excluded,
            errors="ignore"
        )

        probability = self.refund_model.predict_proba(X)[0][1]

        return {
            "tool": "refund_predictor",
            "order_id": str(order_id),
            "refund_risk": round(float(probability), 4)
        }

    def retrieve_policy(self, question):

        answer = answer_policy_question(
            question,
            self.policy_retriever
        )

        return {
            "tool": "policy_retriever",
            "answer": answer
        }

    def respond(self, message, order_id=None):

        text = message.lower()

        if (
            "policy" in text
            or "eligible" in text
            or "rules" in text
        ):
            result = self.retrieve_policy(message)

        elif (
            "refund risk" in text
            or "predict refund" in text
            or "risk score" in text
        ):
            if order_id is None:
                result = {
                    "error": "Please provide an order ID"
                }
            else:
                result = self.predict_refund(order_id)

        else:
            result = self.classify_ticket(message)

        self.memory.append({
            "user_message": message,
            "order_id": order_id,
            "result": result
        })

        return result

    def show_memory(self):
        return self.memory


def main():

    agent = SwiggyCareAgent()

    tests = [
        ("My food delivery is very late", None),
        ("What is the policy for missing food?", None),
        ("I received the wrong item", None)
    ]

    report = [
        "# Part E: Agent Evaluation Report",
        "",
        "## Agent design",
        "",
        "The system uses rule-based tool routing.",
        "It connects the ticket classifier, refund-risk",
        "model and policy retriever.",
        "Memory is stored within the active session.",
        "",
        "## Demonstration results",
        ""
    ]

    for message, order_id in tests:

        result = agent.respond(
            message,
            order_id=order_id
        )

        print("\nUser:", message)
        print("Agent:", result)

        report.append(f"### User: {message}")
        report.append("")
        report.append("```json")
        report.append(
            json.dumps(result, indent=2)
        )
        report.append("```")
        report.append("")

    print("\nConversation memory:")
    print(json.dumps(agent.show_memory(), indent=2))

    report.append("## Conversation memory")
    report.append("")
    report.append(
        f"Number of remembered interactions: "
        f"{len(agent.show_memory())}"
    )
    report.append("")
    report.append("## Limitations")
    report.append("")
    report.append(
        "This is a deterministic, rule-based agent, "
        "not a generative language model."
    )
    report.append(
        "Memory is temporary and does not persist "
        "after the program exits."
    )
    report.append(
        "Refund predictions use the saved model and "
        "must not be treated as verified refund eligibility."
    )

    report_path = ROOT / "docs" / "agent_report.md"

    report_path.parent.mkdir(exist_ok=True)

    report_path.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nPART E AGENT COMPLETED")
    print("Report saved:", report_path)


if __name__ == "__main__":
    main()