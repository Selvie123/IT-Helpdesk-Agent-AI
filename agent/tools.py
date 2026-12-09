from knowledge_base import knowledge_base


def identify_issue(user_issue):
	issue = user_issue.lower()

	for keyword, details in knowledge_base.items():
		if keyword in issue:
			return {
				"issue_type": details["title"],
				"solutions": details["solutions"]
			}

	return {
		"issue_type": "General IT Issue",
		"solutions": [
			"Please check your system and internet connection.",
			"Restart the application.",
			"Contact IT Support for further assistance."
		]
	}
