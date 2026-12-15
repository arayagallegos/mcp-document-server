from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.prompts import base
from pydantic import Field
mcp = FastMCP("DocumentMCP", log_level="ERROR")


docs = {
    "deposition.md": "This deposition covers the testimony of Angela Smith, P.E.",
    "report.pdf": "The report details the state of a 20m condenser tower.",
    "financials.docx": "These financials outline the project's budget and expenditures.",
    "outlook.pdf": "This document presents the projected future performance of the system.",
    "plan.md": "The plan outlines the steps for the project's implementation.",
    "spec.txt": "These specifications define the technical requirements for the equipment.",
}

# TODO: Write a tool to read a doc

@mcp.tool(
    name="read_doc_contents",
    description="Read the contents of a document.",
)

def read_doc(
        doc_id:str= Field(description="The ID of the document to read.")
):
        if doc_id not in docs:
            raise ValueError(f"Document with ID '{doc_id}' not found in list of documents.")
        return f"Contents of document '{doc_id}': {docs[doc_id]}"


# TODO: Write a tool to edit a doc

@mcp.tool(
     name="edit_doc_contents",
     description="Edit the contents of a document.",
)

def edit_doc(
          doc_id:str= Field(description="The ID of the document to edit."),
          new_content:str= Field(description="The new content to replace the existing document content."),
          old_content:str= Field(description="The old content of the document to be replaced.")
):
            if doc_id not in docs:
                raise ValueError(f"Document with ID '{doc_id}' not found in list of documents.")
            if old_content not in docs[doc_id]:
                raise ValueError(f"Old content does not match the current content of the document '{doc_id}'.")
            docs[doc_id] = docs[doc_id].replace(old_content, new_content)
            return f"Document '{doc_id}' has been updated successfully."


# TODO: Write a resource to return all doc id's

@mcp.resource(
      "docs://documents",
      mime_type="application/json",
)

def list_docs() -> list[str]:
    return list(docs.keys())

# TODO: Write a resource to return the contents of a particular doc

@mcp.resource(
      "docs://documents/{doc_id}",
      mime_type="text/plain",
)

def fetch_doc(doc_id: str) -> str:
    if doc_id not in docs:
        raise ValueError(f"Document with ID '{doc_id}' not found in list of documents.")
    return docs[doc_id]

# TODO: Write a prompt to rewrite a doc in markdown format

@mcp.prompt(
    name="rewrite_doc_markdown",
    description="Rewrite a document in markdown format.",
)

def format_doc(
     doc_id:str= Field(description="The ID of the document to rewrite."),
) -> list[base.Message]:
     prompt = f"""
Your goal is to reformat a document to be written with markdown syntax. 
The ID of the document you need to reformat is: 
<document_id>
{doc_id}
</document_id>
Add in headers, bullet points, and other markdown formatting as appropriate.
Use the 'edit_doc_contents' tool to update the document with the new markdown content.
"""

     return [
          base.UserMessage(prompt)
     ]

# TODO: Write a prompt to summarize a doc


if __name__ == "__main__":
    mcp.run(transport="stdio")
