

#deploying agent to agent runtime in Gemini platform, successful deployment provided RESOURCE_ID, and this value is used for registration.
adk deploy agent_engine --project=$PROJECT_ID --region=$LOCATION_ID --display_name="Support Coordinator" Support_Agent



#ADK SDK deployment:

remote_agent =. client.agent_engine.create(agent=local_agent,
config={
    "display_name": "Order Support_Agent",
    "min_instance": 1,
    "max_instance":10,
    "resource_limit":{"cpu":"4","memory":"8Gi"}
})


#remote_agent.api_resource.name retuens the resource path, and string details can be used for registration.






