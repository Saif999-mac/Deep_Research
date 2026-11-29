
from agents import Runner, trace, gen_trace_id
from search_agent import search_agent
from planner_agent import planner_agent, WebSearchItem, WebSearchPlan
from writer_agent import writer_agent
from email_agent import email_agent

import asyncio


class ResearchManager:

    async def run(self, query: str):
        """Run the deep research process and yield status updates and report."""

        trace_id = gen_trace_id()

        with trace("Research trace", trace_id=trace_id):

            trace_url = (
                f"https://platform.openai.com/traces/trace?trace_id={trace_id}"
            )

            yield f"Starting research. Trace: {trace_url}"

            try:
                # Step 1: Plan searches
                search_plan = await self.plan_searches(query)

                yield (
                    f"Searches planned, starting "
                    f"{len(search_plan.searches)} searches..."
                )

                # Step 2: Perform searches
                search_results = await self.perform_searches(search_plan)

                yield "Searches complete, writing report..."

                # Step 3: Write report
                report = await self.write_report(query, search_results)

                yield "Report written, sending email..."

                # Step 4: Send email
                await self.send_email(report)

                yield "Email sent, research complete"

                # Step 5: Return Markdown report
                yield report

            except Exception as e:
                yield f"ERROR: {type(e).__name__}: {str(e)}"

                # Re-raise so tracing captures the error
                raise

    async def plan_searches(self, query: str) -> WebSearchPlan:
        """Plan the searches to perform for the query."""

        result = await Runner.run(
            planner_agent,
            f"Query: {query}"
        )

        return result.final_output

    async def perform_searches(
        self,
        search_plan: WebSearchPlan
    ) -> list[str]:

        """Perform all planned searches concurrently."""

        tasks = [
            self.search(item)
            for item in search_plan.searches
        ]

        return await asyncio.gather(*tasks)

    async def search(self, item: WebSearchItem) -> str:
        """Perform an individual search."""

        input_message = (
            f"Search term: {item.query}\n"
            f"Reason for searching: {item.reason}"
        )

        result = await Runner.run(
            search_agent,
            input_message
        )

        return result.final_output

    async def write_report(
        self,
        query: str,
        search_results: list[str]
    ) -> str:

        """Write the research report using the writer agent."""

        input_message = (
            f"Original query: {query}\n\n"
            f"Summarized search results:\n"
            f"{search_results}"
        )

        result = await Runner.run(
            writer_agent,
            input_message
        )

        # Nemotron free returns plain Markdown string
        report = result.final_output

        if not isinstance(report, str):
            raise TypeError(
                f"Expected writer output to be str, "
                f"got {type(report).__name__}"
            )

        if not report.strip():
            raise ValueError("Writer agent returned an empty report.")

        return report

    async def send_email(self, report: str) -> None:
        """Send the Markdown research report by email."""

        await Runner.run(
            email_agent,
            report
        )
