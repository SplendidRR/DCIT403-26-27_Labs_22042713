from react_agent import run_agent

print("--- Running 5 Additional Tests ---")

# 1. Needs both tools
run_agent("What is the capital of Bono East Region, and what is 15 * 24?", trace_file="evidence/trace_2.txt")

# 2. Wikipedia page that doesn't exist
run_agent("What is the history of the fictional Zorblax Empire?", trace_file="evidence/trace_3.txt")

# 3. Needs no tool
run_agent("Hello! How are you today?", trace_file="evidence/trace_4.txt")

# 4. Deliberately badly worded
run_agent("umm 5 times 6 plus... wait no, 5 times 6 PLUS 10? thanks", trace_file="evidence/trace_5.txt")

# 5. Needs an unavailable tool (tests error handling)
run_agent("Send an email to the manager and tell me the time.", trace_file="evidence/trace_6.txt")
