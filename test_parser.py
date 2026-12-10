import json
from parsers.greenhouse import parse_greenhouse_job
from parsers.lever import parse_lever_job
# Open the saved Greenhouse API response
file = open("fixtures/cloudflare_greenhouse.json", "r",encoding="utf-8")
data = json.load(file)
file.close()
# Extract the jobs list
jobs = data["jobs"]
# Get the first job
job = jobs[0]
# Pass the job to our parser
result = parse_greenhouse_job(job)
# Display the parsed result
print(result)
file = open("fixtures/palantir_lever.json", "r", encoding="utf-8")
data = json.load(file)
file.close()

job = data[0]
result = parse_lever_job(job)
print(result)