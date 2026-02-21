import json

class QueryAnalyzer:
    @staticmethod
    def parse_explain_json(explain_output):
        """
        Parses the JSON output of EXPLAIN (ANALYZE, BUFFERS, FORMAT JSON)
        """
        if not explain_output or not isinstance(explain_output, list):
            return None
        
        plan = explain_output[0]['Plan']
        execution_time = explain_output[0].get('Execution Time', 0)
        planning_time = explain_output[0].get('Planning Time', 0)
        
        metrics = {
            "execution_time_ms": execution_time,
            "planning_time_ms": planning_time,
            "total_cost": plan.get('Total Cost', 0),
            "actual_rows": plan.get('Actual Rows', 0),
            "estimated_rows": plan.get('Plan Rows', 0),
            "buffer_hits": plan.get('Shared Hit Blocks', 0),
            "buffer_reads": plan.get('Shared Read Blocks', 0),
            "scan_type": plan.get('Node Type', 'Unknown'),
            "operations": []
        }
        
        # Recursively extract sub-operations
        QueryAnalyzer._extract_operations(plan, metrics["operations"])
        
        return metrics

    @staticmethod
    def _extract_operations(plan_node, operations_list):
        op = {
            "type": plan_node.get('Node Type'),
            "cost": plan_node.get('Total Cost'),
            "rows": plan_node.get('Actual Rows'),
            "relation": plan_node.get('Relation Name', 'N/A')
        }
        operations_list.append(op)
        
        if 'Plans' in plan_node:
            for sub_plan in plan_node['Plans']:
                QueryAnalyzer._extract_operations(sub_plan, operations_list)

    @staticmethod
    def get_recommendation(metrics):
        """
        Basic heuristic-based recommendation
        """
        recommendations = []
        
        if "Seq Scan" in metrics["scan_type"]:
            if metrics["actual_rows"] > 1000:
                recommendations.append("High row count detected in Sequential Scan. Consider adding an index on the filter column.")
        
        if metrics["actual_rows"] > 10 * metrics["estimated_rows"] or metrics["estimated_rows"] > 10 * metrics["actual_rows"]:
            recommendations.append("Significant discrepancy between estimated and actual rows. Consider running 'ANALYZE' on the involved tables.")
            
        if not recommendations:
            recommendations.append("Query looks optimized for the current dataset.")
            
        return recommendations
