resource "aws_iam_role" "lambda_execution" {
  name = "self-healing-lambda-execution-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "lambda.amazonaws.com"
        }
      }
    ]
  })
}

# Allow Lambda to write logs to CloudWatch
resource "aws_iam_role_policy_attachment" "lambda_basic_execution" {
  role       = aws_iam_role.lambda_execution.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

# Allow Lambda to publish X-Ray traces
resource "aws_iam_role_policy_attachment" "lambda_xray" {
  role       = aws_iam_role.lambda_execution.name
  policy_arn = "arn:aws:iam::aws:policy/AWSXRayDaemonWriteAccess"
}

# Allow Lambda to reboot only our monitoring EC2 instance
resource "aws_iam_role_policy" "lambda_ec2_recovery" {
  name = "self-healing-ec2-recovery"
  role = aws_iam_role.lambda_execution.id

  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Action = [
          "ec2:RebootInstances"
        ]
        Resource = aws_instance.monitor.arn
      }
    ]
  })
}

# Lambda recovery handler
resource "aws_lambda_function" "recovery_handler" {
  function_name = "self-healing-recovery-handler"
  role          = aws_iam_role.lambda_execution.arn

  runtime = "python3.12"
  handler = "lambda_function.lambda_handler"

  filename = "${path.module}/../lambda/recovery_handler/function.zip"

  source_code_hash = filebase64sha256(
    "${path.module}/../lambda/recovery_handler/function.zip"
  )

  timeout     = 30
  memory_size = 128

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = {
      RECOVERY_INSTANCE_ID = aws_instance.monitor.id
      ENABLE_AUTO_REBOOT   = "false"
    }
  }

  depends_on = [
    aws_iam_role_policy_attachment.lambda_basic_execution,
    aws_iam_role_policy_attachment.lambda_xray,
    aws_iam_role_policy.lambda_ec2_recovery
  ]
}

# Allow SNS to invoke Lambda
resource "aws_lambda_permission" "allow_sns" {
  statement_id  = "AllowExecutionFromSNS"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.recovery_handler.function_name
  principal     = "sns.amazonaws.com"
  source_arn    = "arn:aws:sns:ap-southeast-2:774683226490:self-healing-cloud-alerts"
}

# Connect SNS to Lambda
resource "aws_sns_topic_subscription" "lambda_subscription" {
  topic_arn = "arn:aws:sns:ap-southeast-2:774683226490:self-healing-cloud-alerts"
  protocol  = "lambda"
  endpoint  = aws_lambda_function.recovery_handler.arn

  depends_on = [
    aws_lambda_permission.allow_sns
  ]
}
