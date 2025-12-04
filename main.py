"""
TeamZamp Agent - AI Coding Assistant with Command Execution
Main entry point for the application
"""
from langchain_core.messages import ToolMessage
from langgraph.checkpoint.mongodb import MongoDBSaver
from src.getAudio import getSoundfromUser
from src.graph import create_graph
from src.utils.console import (
    print_header, print_user_message, print_assistant_message,
    print_tool_execution, print_tool_result, print_error,
    print_success, print_warning, print_divider, Colors
)
from src.utils.logger import setup_logger
from src.config import Config
import sys
import traceback
from pathlib import Path


sys.path.insert(0, str(Path(__file__).parent))


logger = setup_logger(
    "teamzamp_agent",
    log_file="agent" if Config.ENABLE_FILE_LOGGING else None,
    level=Config.LOG_LEVEL
)


def process_stream_event(event: dict, last_message_type: str) -> str:
    """
    Process and display stream events with proper formatting

    Args:
        event: Event from the graph stream
        last_message_type: Type of the last message processed

    Returns:
        Current message type
    """
    if "messages" not in event:
        return last_message_type

    messages = event["messages"]
    if not messages:
        return last_message_type

    last_msg = messages[-1]
    msg_type = type(last_msg).__name__

    if msg_type == "AIMessage":
        content = last_msg.content

        if hasattr(last_msg, 'tool_calls') and last_msg.tool_calls:
            if content:
                print_assistant_message(content)

            for tool_call in last_msg.tool_calls:
                tool_name = tool_call.get("name", "unknown")
                tool_args = tool_call.get("args", {})
                print_tool_execution(tool_name, tool_args)
        else:
            if content and last_message_type != "AIMessage":
                print_assistant_message(content)

    elif msg_type == "ToolMessage":
        result = last_msg.content
        print_tool_result(result)

    return msg_type


def run_conversation_loop(graph, config: dict):
    """
    Main conversation loop

    Args:
        graph: Compiled LangGraph instance
        config: Configuration dictionary for the graph
    """
    print_success("Agent initialized successfully!")
    print_divider()

    iteration = 0
    max_iterations = Config.MAX_ITERATIONS

    while iteration < max_iterations:
        try:
            iteration += 1

            if Config.ENABLE_AUDIO:
                try:
                    print(
                        f"\n{Colors.DIM}🎤 Listening... (Speak now){Colors.RESET}")
                    user_input = getSoundfromUser()

                    if not user_input:
                        print_warning("No speech detected. Please try again.")
                        continue

                except Exception as e:
                    logger.error(f"Audio input error: {e}")
                    print_error(
                        "Failed to get audio input. Falling back to text input.")
                    user_input = input(
                        f"\n{Colors.USER}👤 You: {Colors.RESET}").strip()
            else:
                user_input = input(
                    f"\n{Colors.USER}👤 You: {Colors.RESET}").strip()

            if not user_input:
                print_warning("Empty input. Please type something.")
                continue

            if user_input.lower() in ['exit', 'quit', 'bye', 'goodbye']:
                print_success("Goodbye! Have a great day! 👋")
                break

            print_user_message(user_input)
            print_divider()

            last_message_type = ""

            try:
                for event in graph.stream(
                    {"messages": [{"role": "user", "content": user_input}]},
                    config=config,
                    stream_mode="values"
                ):
                    last_message_type = process_stream_event(
                        event, last_message_type)

                print()  
                print_divider()

            except KeyboardInterrupt:
                print_warning("\n⚠️ Interrupted by user")
                continue

            except Exception as e:
                logger.error(f"Stream error: {e}")
                logger.debug(traceback.format_exc())
                print_error(f"Error processing response: {str(e)}")
                print_warning("The conversation will continue...")

        except KeyboardInterrupt:
            print_warning(
                "\n\n⚠️ Interrupted. Type 'exit' to quit or continue chatting.")
            continue

        except Exception as e:
            logger.error(f"Conversation loop error: {e}")
            logger.debug(traceback.format_exc())
            print_error(f"Unexpected error: {str(e)}")
            print_warning("Attempting to continue...")


def init_agent():
    """
    Initialize and run the agent
    """
    try:
        
        print_header("TeamZamp Agent - AI Coding Assistant")

        
        logger.info("Validating configuration...")
        Config.validate()

        
        logger.info("Setting up directories...")
        Config.ensure_directories()
        print_success(f"Output directory: {Config.OUTPUT_DIR}")
        print_success(f"Logs directory: {Config.LOGS_DIR}")

        #checkpointer
        logger.info("Connecting to MongoDB...")
        print(f"{Colors.DIM}Connecting to MongoDB...{Colors.RESET}")

        with MongoDBSaver.from_conn_string(
            Config.MONGODB_URI,
            db_name=Config.MONGODB_DATABASE
        ) as checkpointer:
            print_success("Connected to MongoDB")

            # Create graph
            logger.info("Building agent graph...")
            graph = create_graph(checkpointer)
            print_success("Agent graph compiled")

            
            config = {
                "configurable": {
                    "thread_id": Config.THREAD_ID
                }
            }

            logger.info(f"Thread ID: {Config.THREAD_ID}")
            logger.info(f"Model: {Config.OPENAI_MODEL}")
            logger.info(
                f"Audio input: {'Enabled' if Config.ENABLE_AUDIO else 'Disabled'}")

            
            run_conversation_loop(graph, config)

    except ValueError as e:
        print_error(f"Configuration error: {str(e)}")
        logger.error(f"Configuration error: {e}")
        sys.exit(1)

    except KeyboardInterrupt:
        print_warning("\n\nShutting down gracefully...")
        logger.info("Agent shut down by user")

    except Exception as e:
        print_error(f"Fatal error: {str(e)}")
        logger.error(f"Fatal error: {e}")
        logger.debug(traceback.format_exc())
        sys.exit(1)


if __name__ == "__main__":
    init_agent()
