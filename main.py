import pandas as pd

file_path = 'dados.xlsx'

try:
    df = pd.read_excel(file_path)

    # Data transformation
    df['Dat. início do período'] = pd.to_datetime(df['Dat. início do período'], errors='coerce')
    df['Year'] = df['Dat. início do período'].dt.year
    
    # Aggregating revenue by year
    yearly_revenue = df.groupby('Year')['Valor arrecadação'].sum().reset_index()

    # Formatting for professional display
    print("Yearly Revenue Summary:")
    print(yearly_revenue.style.format({"Valor arrecadação": "USD {:,.2f}"}))

    # Exporting the results to a CSV file
    output_name = 'yearly_revenue_report.csv'
    yearly_revenue.to_csv(output_name, index=False)
    
    print(f"\nReport successfully exported to: {output_name}")

except Exception as e:
    print(f"Execution error: {e}")