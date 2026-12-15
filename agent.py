from google.adk import Any
from google.adk import Context
from google.adk import Workflow
from google.adk.apps import App
from google.adk.events.event import event
from google.adk.integrations.agent_registry import AgentRegistry
from google.adk.tools import VertexAiSearchTool
from google.adk.tools.google_search_tool import GoogleSearchTool

from google.adk.workflow import JoinNode, node

from .tools impoty find_similar_bugs, validate_tool_params

dotenv.load_dotenv()

###  confiog & registry init

Model=os.environ["MODEL"]
MCP_SERVER_NAME=os.
PROJECT_ID=os.
LOCATION=os.
DATASTORE_LOCATION=os.
MCP_SERVER_LOCATION=os.


#init agent registry
registry =  AgentRegistry(project_id=PROJECT_ID, locatiopn=MCP_SERVER_LOCATION)

#Root Coordinatr Agent
coordinator = Agent(
name="coordinator",
model="MODEL",
instruction="""

Yopu are a DevSecOps incident coordinator.
Analyse the users reported incident query and extract:
1. The main error message or excepton name.
2. Key stack trace lines if preset.
3. The affected programming language or framework.

provide a clean, focussed search query containing these terms.

"""
output_key="clean_query",
)



##Internal knolegde Nodes
@node(name="query_bq_node")
def query_bq(ctx: Context, node_input: Any) -> Event:
  """Runs semantic BQ vector search to find similar past incident reports"""

result =find_similar_bugs(str(node_input))
return Event(state={"query_bq_node":result},output=result)


vais_tool = VertexAiSearch(
data_store_id=(
  f"project/{PROJET_ID}/;locations/{DATASTORE_LOCATIONS}/collectios/"
  f"default_collection/dataStores/{DATASTORE_ID}"
),
  bypass_multi_tools_limit=True,
)

search_vais_agent = Agent(
  name="search_vias_agent",
  model="",
  instructiions="""
  You are the internal documentation searcher.
  Search the internal dos usong Vertex AI Search Tool for details matching the inciodent query: {clean_query}

  Output a clar list of matching pages, errors, or troubleshootiong process yoiu find.
  """,
  tools=[vais_tool
)


##Internal Tool
internal_analyst = Agent(
  name="internal_analyst",
  instructions="""
  """,

  output_key="internal_response"
)

##External web serach
google_search =  GoogleSearchTool(bypass_multi_tools_limit=True)

web_search_agent= Agent(
  name="web_search_agent",
  model=,
  instructions="""

  """,
  tools=[google_search],
  before_tool_callback=validate_tool_params,
  output_key="exteranl_web_earch_response",
)

##define MCP toolset
developer_kb_mcp = registry.get_mcp_toolset(
  f"project/{PROJECT_ID}/locations/{MCP_SERVER_LOCATION}/mcpServers/{MCP_SERVER_NAME}"
)

mcp_kb_agent= Agent(
  name="mcp_kb_agent",
  model=,
  instaructions="""

  """,
  tools=[developer_kb_mcp],
  output_key="external_mcp_kb_response",
  
)


merge_join = JoinNode(name="merge")
##Synthesis amd grounding agent

synthesis_agent = Agent(
  name="synthesis_agent",
  model=,
  instructions="""

  you have access to:
  - Internal Knoledge Repot:{internal_response}
  - External Web Search findinsg: {external_web_search_response}
  - Extermal KB findings:{external_kb_response}

  Provide a structured resolution report with:
  - Source atribution
  -Sumamry of issue
  - recommended action Strps(clear, numbered)
  - references(Internal docs, bugs, extrenal links)
  """,
  
)


###Main workflow definotiopns
root_agent = Workflow(
  name="devsecops_workflow",
  edges=[
    ('START',coordinator),
    (coordinator,query_bq),
    (query_bq, search_vias_agent),
    (coordinator, web_search_agent),
    (coordinator,mcp_kb_agent),
    (search_vias_agent,internal_analysy),
    (we_search_agent, merge_join),
    (mcp_kb_agent, merge_join),
    (intermnal_analyst, merge_join),
    (merge_join, synthesus_agent),
  ]
)
##App definition

app=App(
  name="support_agent",
  root_agent=root_agent,
)


