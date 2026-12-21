
resource "aws_cloudwatch_dashboard" "self_healing" {
  dashboard_name = "Self-Healing-Cloud-Infrastructure"

  dashboard_body = jsonencode({
    widgets = [

      # Project information
      {
        type   = "text"
        x      = 0
        y      = 0
        width  = 24
        height = 3

        properties = {
          markdown = "# Self-Healing Cloud Infrastructure\n\nAWS infrastructure monitoring, alarm detection and serverless recovery monitoring. EC2 automatic reboot is currently disabled (dry-run mode)."
        }
      },

      # EC2 CPU utilization
      {
        type   = "metric"
        x      = 0
        y      = 3
        width  = 12
        height = 6

        properties = {
          title  = "EC2 CPU Utilization"
          region = "ap-southeast-2"
          period = 300
          stat   = "Average"
          view   = "timeSeries"

          metrics = [
            [
              "AWS/EC2",
              "CPUUtilization",
              "InstanceId",
              aws_instance.monitor.id
            ]
          ]
        }
      },

      # CloudWatch alarm status
      {
        type   = "alarm"
        x      = 12
        y      = 3
        width  = 12
        height = 6

        properties = {
          title = "High CPU Alarm Status"

          alarms = [
            aws_cloudwatch_metric_alarm.high_cpu.arn
          ]
        }
      },

      # Lambda invocations and errors
      {
        type   = "metric"
        x      = 0
        y      = 9
        width  = 12
        height = 6

        properties = {
          title  = "Lambda Invocations and Errors"
          region = "ap-southeast-2"
          period = 300
          stat   = "Sum"
          view   = "timeSeries"

          metrics = [
            [
              "AWS/Lambda",
              "Invocations",
              "FunctionName",
              aws_lambda_function.recovery_handler.function_name
            ],
            [
              "AWS/Lambda",
              "Errors",
              "FunctionName",
              aws_lambda_function.recovery_handler.function_name
            ]
          ]
        }
      },

      # Lambda execution duration
      {
        type   = "metric"
        x      = 12
        y      = 9
        width  = 12
        height = 6

        properties = {
          title  = "Lambda Execution Duration"
          region = "ap-southeast-2"
          period = 300
          stat   = "Average"
          view   = "timeSeries"

          metrics = [
            [
              "AWS/Lambda",
              "Duration",
              "FunctionName",
              aws_lambda_function.recovery_handler.function_name
            ]
          ]
        }
      }
    ]
  })
}

output "cloudwatch_dashboard_name" {
  description = "CloudWatch monitoring dashboard name"
  value       = aws_cloudwatch_dashboard.self_healing.dashboard_name
}

output "cloudwatch_dashboard_url" {
  description = "CloudWatch dashboard URL"
  value       = "https://ap-southeast-2.console.aws.amazon.com/cloudwatch/home?region=ap-southeast-2#dashboards:name=${aws_cloudwatch_dashboard.self_healing.dashboard_name}"
}
